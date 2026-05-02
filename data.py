# Pakistan Stock Exchange (PSX) Sample Data
# This module contains mock data for learning purposes

PSX_STOCKS = [
    {
        "symbol": "OGDC",
        "name": "Oil & Gas Development Company",
        "sector": "Oil & Gas",
        "price": 125.45,
        "change": 2.35,
        "change_percent": 1.91,
        "volume": 1250000,
        "market_cap": "537.2B",
        "high": 127.00,
        "low": 123.20,
        "open": 123.50,
        "previous_close": 123.10
    },
    {
        "symbol": "HBL",
        "name": "Habib Bank Limited",
        "sector": "Banking",
        "price": 142.80,
        "change": -1.20,
        "change_percent": -0.83,
        "volume": 890000,
        "market_cap": "198.5B",
        "high": 144.50,
        "low": 141.00,
        "open": 144.00,
        "previous_close": 144.00
    },
    {
        "symbol": "MCB",
        "name": "MCB Bank Limited",
        "sector": "Banking",
        "price": 285.50,
        "change": 3.50,
        "change_percent": 1.24,
        "volume": 650000,
        "market_cap": "168.3B",
        "high": 287.00,
        "low": 282.00,
        "open": 282.00,
        "previous_close": 282.00
    },
    {
        "symbol": "UBL",
        "name": "United Bank Limited",
        "sector": "Banking",
        "price": 178.25,
        "change": 0.75,
        "change_percent": 0.42,
        "volume": 520000,
        "market_cap": "145.2B",
        "high": 179.50,
        "low": 177.00,
        "open": 177.50,
        "previous_close": 177.50
    },
    {
        "symbol": "ENGRO",
        "name": "Engro Corporation",
        "sector": "Fertilizer",
        "price": 315.75,
        "change": 5.25,
        "change_percent": 1.69,
        "volume": 420000,
        "market_cap": "198.7B",
        "high": 318.00,
        "low": 310.50,
        "open": 310.50,
        "previous_close": 310.50
    },
    {
        "symbol": "LUCK",
        "name": "Lucky Cement Limited",
        "sector": "Cement",
        "price": 685.00,
        "change": -8.50,
        "change_percent": -1.23,
        "volume": 280000,
        "market_cap": "221.4B",
        "high": 695.00,
        "low": 680.00,
        "open": 693.50,
        "previous_close": 693.50
    },
    {
        "symbol": "PSO",
        "name": "Pakistan State Oil",
        "sector": "Oil Marketing",
        "price": 245.30,
        "change": 4.30,
        "change_percent": 1.79,
        "volume": 380000,
        "market_cap": "98.5B",
        "high": 248.00,
        "low": 241.00,
        "open": 241.00,
        "previous_close": 241.00
    },
    {
        "symbol": "FFC",
        "name": "Fauji Fertilizer Company",
        "sector": "Fertilizer",
        "price": 138.90,
        "change": -0.60,
        "change_percent": -0.43,
        "volume": 450000,
        "market_cap": "177.8B",
        "high": 140.00,
        "low": 138.00,
        "open": 139.50,
        "previous_close": 139.50
    },
    {
        "symbol": "BAHL",
        "name": "Bank Alfalah Limited",
        "sector": "Banking",
        "price": 52.40,
        "change": 0.90,
        "change_percent": 1.75,
        "volume": 2100000,
        "market_cap": "92.3B",
        "high": 53.00,
        "low": 51.50,
        "open": 51.50,
        "previous_close": 51.50
    },
    {
        "symbol": "PPL",
        "name": "Pakistan Petroleum Limited",
        "sector": "Oil & Gas",
        "price": 95.80,
        "change": 1.20,
        "change_percent": 1.27,
        "volume": 750000,
        "market_cap": "256.7B",
        "high": 96.50,
        "low": 94.60,
        "open": 94.60,
        "previous_close": 94.60
    },
    {
        "symbol": "TRG",
        "name": "TRG Pakistan",
        "sector": "Technology",
        "price": 178.50,
        "change": 8.50,
        "change_percent": 5.00,
        "volume": 3200000,
        "market_cap": "48.9B",
        "high": 182.00,
        "low": 170.00,
        "open": 170.00,
        "previous_close": 170.00
    },
    {
        "symbol": "DCL",
        "name": "Dewan Cement Limited",
        "sector": "Cement",
        "price": 12.85,
        "change": -0.15,
        "change_percent": -1.15,
        "volume": 1850000,
        "market_cap": "8.2B",
        "high": 13.10,
        "low": 12.70,
        "open": 13.00,
        "previous_close": 13.00
    }
]

# Historical data generator for charts
def get_historical_data(symbol, days=30):
    """Generate mock historical price data for a stock"""
    import random
    from datetime import datetime, timedelta

    stock = next((s for s in PSX_STOCKS if s["symbol"] == symbol), None)
    if not stock:
        return []

    base_price = stock["price"]
    data = []
    current_date = datetime.now()

    for i in range(days):
        date = current_date - timedelta(days=days - i)
        # Generate random price movement
        daily_change = random.uniform(-0.03, 0.03)
        price = base_price * (1 + daily_change)
        base_price = price

        data.append({
            "date": date.strftime("%Y-%m-%d"),
            "price": round(price, 2),
            "open": round(price * random.uniform(0.99, 1.01), 2),
            "high": round(price * random.uniform(1.00, 1.03), 2),
            "low": round(price * random.uniform(0.97, 1.00), 2),
            "volume": random.randint(100000, 2000000)
        })

    return data

# Sector-wise distribution
SECTORS = {
    "Banking": {"stocks": 4, "avg_change": 0.89},
    "Oil & Gas": {"stocks": 2, "avg_change": 1.59},
    "Fertilizer": {"stocks": 2, "avg_change": 0.63},
    "Cement": {"stocks": 2, "avg_change": -1.19},
    "Oil Marketing": {"stocks": 1, "avg_change": 1.79},
    "Technology": {"stocks": 1, "avg_change": 5.00}
}

# Market indices
INDICES = {
    "KSE-100": {
        "value": 78945.32,
        "change": 456.78,
        "change_percent": 0.58,
        "high": 79123.45,
        "low": 78456.78
    },
    "KSE-30": {
        "value": 25678.90,
        "change": 123.45,
        "change_percent": 0.48,
        "high": 25800.00,
        "low": 25500.00
    },
    "KSE-All": {
        "value": 45234.56,
        "change": 234.56,
        "change_percent": 0.52,
        "high": 45500.00,
        "low": 45000.00
    }
}

# Market summary
MARKET_SUMMARY = {
    "advances": 245,
    "declines": 189,
    "unchanged": 42,
    "total_volume": 185500000,
    "total_value": 7850000000,
    "total_trades": 45230
}

# Portfolio sample data
SAMPLE_PORTFOLIO = [
    {"symbol": "OGDC", "shares": 100, "avg_price": 118.50},
    {"symbol": "HBL", "shares": 50, "avg_price": 138.00},
    {"symbol": "ENGRO", "shares": 25, "avg_price": 305.00},
    {"symbol": "TRG", "shares": 200, "avg_price": 145.00}
]
