from flask import Flask, render_template, jsonify, request
from data import PSX_STOCKS, get_historical_data, SECTORS, INDICES, MARKET_SUMMARY, SAMPLE_PORTFOLIO

app = Flask(__name__)

@app.route("/")
def dashboard():
    """Main dashboard showing market overview"""
    # Calculate top gainers and losers
    sorted_by_change = sorted(PSX_STOCKS, key=lambda x: x["change_percent"], reverse=True)
    top_gainers = sorted_by_change[:5]
    top_losers = sorted_by_change[-5:][::-1]
    most_active = sorted(PSX_STOCKS, key=lambda x: x["volume"], reverse=True)[:5]

    return render_template("dashboard.html",
                         indices=INDICES,
                         market_summary=MARKET_SUMMARY,
                         top_gainers=top_gainers,
                         top_losers=top_losers,
                         most_active=most_active,
                         sectors=SECTORS)

@app.route("/stocks")
def stocks():
    """All stocks listing page"""
    sector_filter = request.args.get("sector", "All")
    search = request.args.get("search", "").lower()

    filtered_stocks = PSX_STOCKS

    if sector_filter != "All":
        filtered_stocks = [s for s in filtered_stocks if s["sector"] == sector_filter]

    if search:
        filtered_stocks = [s for s in filtered_stocks
                         if search in s["symbol"].lower() or search in s["name"].lower()]

    # Sort by symbol
    filtered_stocks = sorted(filtered_stocks, key=lambda x: x["symbol"])

    return render_template("stocks.html",
                         stocks=filtered_stocks,
                         sectors=list(SECTORS.keys()),
                         current_sector=sector_filter,
                         search=search)

@app.route("/stock/<symbol>")
def stock_detail(symbol):
    """Individual stock detail page"""
    stock = next((s for s in PSX_STOCKS if s["symbol"] == symbol.upper()), None)
    if not stock:
        return "Stock not found", 404

    historical_data = get_historical_data(symbol, 30)

    # Get related stocks from same sector
    related = [s for s in PSX_STOCKS
              if s["sector"] == stock["sector"] and s["symbol"] != symbol][:4]

    return render_template("stock_detail.html",
                         stock=stock,
                         historical_data=historical_data,
                         related=related)

@app.route("/portfolio")
def portfolio():
    """Portfolio tracking page"""
    portfolio_data = []
    total_investment = 0
    total_current_value = 0

    for item in SAMPLE_PORTFOLIO:
        stock = next((s for s in PSX_STOCKS if s["symbol"] == item["symbol"]), None)
        if stock:
            current_value = stock["price"] * item["shares"]
            investment = item["avg_price"] * item["shares"]
            gain_loss = current_value - investment
            gain_loss_percent = (gain_loss / investment) * 100

            portfolio_data.append({
                **stock,
                "shares": item["shares"],
                "avg_price": item["avg_price"],
                "current_value": round(current_value, 2),
                "investment": round(investment, 2),
                "gain_loss": round(gain_loss, 2),
                "gain_loss_percent": round(gain_loss_percent, 2)
            })

            total_investment += investment
            total_current_value += current_value

    total_gain_loss = total_current_value - total_investment
    total_gain_loss_percent = (total_gain_loss / total_investment * 100) if total_investment > 0 else 0

    return render_template("portfolio.html",
                         portfolio=portfolio_data,
                         total_investment=round(total_investment, 2),
                         total_current_value=round(total_current_value, 2),
                         total_gain_loss=round(total_gain_loss, 2),
                         total_gain_loss_percent=round(total_gain_loss_percent, 2))

@app.route("/watchlist")
def watchlist():
    """User watchlist page"""
    # Mock watchlist
    watchlist_symbols = ["OGDC", "TRG", "ENGRO", "LUCK"]
    watchlist_stocks = [s for s in PSX_STOCKS if s["symbol"] in watchlist_symbols]
    return render_template("watchlist.html", stocks=watchlist_stocks)

# API endpoints for AJAX requests
@app.route("/api/stocks")
def api_stocks():
    """API endpoint for all stocks data"""
    return jsonify(PSX_STOCKS)

@app.route("/api/stock/<symbol>")
def api_stock(symbol):
    """API endpoint for single stock data"""
    stock = next((s for s in PSX_STOCKS if s["symbol"] == symbol.upper()), None)
    if stock:
        return jsonify(stock)
    return jsonify({"error": "Stock not found"}), 404

@app.route("/api/stock/<symbol>/history")
def api_stock_history(symbol):
    """API endpoint for stock historical data"""
    days = request.args.get("days", 30, type=int)
    data = get_historical_data(symbol.upper(), days)
    return jsonify(data)

@app.route("/api/indices")
def api_indices():
    """API endpoint for market indices"""
    return jsonify(INDICES)

if __name__ == "__main__":
    app.run(debug=True, port=5000)
