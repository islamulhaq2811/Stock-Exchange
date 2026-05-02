# PSX Data Portal - Claude Guide

## Project Overview
A Flask web application for displaying Pakistan Stock Exchange (PSX) market data. Built for educational purposes with simulated/mock data.

**Tech Stack:** Python 3, Flask, Jinja2 Templates, Vanilla JavaScript, CSS3

## Project Structure

```
.
├── app.py                 # Main Flask application - routes & logic
├── data.py               # Mock stock data, sectors, indices, portfolio sample
├── requirements.txt      # Flask dependencies
├── static/
│   ├── css/style.css   # Main stylesheet
│   └── js/main.js      # Frontend utilities & table sorting
└── templates/
    ├── base.html         # Base template with navigation
    ├── dashboard.html    # Market overview page
    ├── stocks.html       # Stock listing with filters
    ├── stock_detail.html # Individual stock page with charts
    ├── portfolio.html    # Portfolio tracking
    └── watchlist.html    # User watchlist
```

## Key Routes

| Route | Template | Purpose |
|-------|----------|---------|
| `/` | dashboard.html | Market overview with indices, gainers, losers |
| `/stocks` | stocks.html | All stocks with sector/search filters |
| `/stock/<symbol>` | stock_detail.html | Stock detail with historical data |
| `/portfolio` | portfolio.html | Portfolio tracking with P/L calculations |
| `/watchlist` | watchlist.html | User's watched stocks |

## API Endpoints

- `GET /api/stocks` - All stocks data
- `GET /api/stock/<symbol>` - Single stock data
- `GET /api/stock/<symbol>/history?days=N` - Historical price data
- `GET /api/indices` - Market indices data

## Data Sources (Mock)

All data comes from `data.py`:
- `PSX_STOCKS`: 12 sample stocks with prices, volume, market cap
- `SECTORS`: Sector distribution (Banking, Oil & Gas, etc.)
- `INDICES`: KSE-100, KSE-30, KSE-All
- `MARKET_SUMMARY`: Market statistics
- `SAMPLE_PORTFOLIO`: Sample holdings for portfolio page

## Frontend Utilities (main.js)

- **Table Sorting**: Click any table header to sort (numeric/text aware)
- **WatchlistManager**: LocalStorage-based watchlist operations
- **PortfolioManager**: LocalStorage-based portfolio operations
- **Formatting Helpers**: `formatCurrency()`, `formatNumber()`

## Development Commands

```bash
# Install dependencies
pip install -r requirements.txt

# Run development server
python app.py
# or
flask run

# Server runs on http://localhost:5000
```

## Adding New Features

### New Page
1. Create route in `app.py`
2. Create template in `templates/`
3. Extend `base.html` for consistent layout
4. Add nav link in `base.html` if needed

### New Stock Data
1. Add entry to `PSX_STOCKS` list in `data.py`
2. Include: symbol, name, sector, price, change, volume, etc.

### API Endpoint
1. Add route with `/api/` prefix
2. Return `jsonify(data)` for AJAX consumption

## Notes

- Data is simulated for learning purposes (not real-time)
- `get_historical_data()` generates random price history
- Watchlist uses browser LocalStorage (not server-side)
- CSS uses Font Awesome icons via CDN
