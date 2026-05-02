// PSX Data Portal - Main JavaScript

document.addEventListener('DOMContentLoaded', function() {
    // Auto-refresh indicator (simulated)
    initAutoRefresh();

    // Initialize any interactive elements
    initInteractiveElements();
});

// Simulate live data updates
function initAutoRefresh() {
    // Add a subtle "live" indicator
    const navbar = document.querySelector('.navbar');
    if (navbar) {
        const liveIndicator = document.createElement('div');
        liveIndicator.className = 'live-indicator';
        liveIndicator.innerHTML = `
            <span class="pulse"></span>
            <span>Learning Mode</span>
        `;
        liveIndicator.style.cssText = `
            position: absolute;
            right: 20px;
            top: 50%;
            transform: translateY(-50%);
            display: flex;
            align-items: center;
            gap: 8px;
            font-size: 0.85rem;
            color: rgba(255,255,255,0.8);
            background: rgba(255,255,255,0.1);
            padding: 6px 12px;
            border-radius: 20px;
        `;

        const pulse = liveIndicator.querySelector('.pulse');
        pulse.style.cssText = `
            width: 8px;
            height: 8px;
            background: #2ecc71;
            border-radius: 50%;
            animation: pulse 2s infinite;
        `;

        // Add pulse animation
        const style = document.createElement('style');
        style.textContent = `
            @keyframes pulse {
                0% { opacity: 1; transform: scale(1); }
                50% { opacity: 0.5; transform: scale(1.2); }
                100% { opacity: 1; transform: scale(1); }
            }
        `;
        document.head.appendChild(style);

        navbar.appendChild(liveIndicator);
    }
}

// Initialize interactive elements
function initInteractiveElements() {
    // Add hover effects to stock rows
    const stockRows = document.querySelectorAll('.stock-row, .related-card');
    stockRows.forEach(row => {
        row.addEventListener('mouseenter', function() {
            this.style.transform = 'translateY(-2px)';
        });
        row.addEventListener('mouseleave', function() {
            this.style.transform = '';
        });
    });

    // Add sort functionality to tables (if present)
    initTableSorting();
}

// Table sorting functionality
function initTableSorting() {
    const tables = document.querySelectorAll('.stocks-table, .holdings-table');

    tables.forEach(table => {
        const headers = table.querySelectorAll('th');

        headers.forEach((header, index) => {
            // Skip action columns
            if (header.textContent.toLowerCase().includes('action')) return;

            header.style.cursor = 'pointer';
            header.addEventListener('click', () => sortTable(table, index));

            // Add sort indicator
            const sortIcon = document.createElement('i');
            sortIcon.className = 'fas fa-sort';
            sortIcon.style.cssText = 'margin-left: 5px; opacity: 0.5; font-size: 0.8em;';
            header.appendChild(sortIcon);
        });
    });
}

function sortTable(table, columnIndex) {
    const tbody = table.querySelector('tbody');
    const rows = Array.from(tbody.querySelectorAll('tr'));
    const header = table.querySelectorAll('th')[columnIndex];

    // Toggle sort direction
    const isAscending = !header.classList.contains('asc');

    // Remove sort classes from all headers
    table.querySelectorAll('th').forEach(th => {
        th.classList.remove('asc', 'desc');
        const icon = th.querySelector('i');
        if (icon) icon.className = 'fas fa-sort';
    });

    // Set current sort
    header.classList.add(isAscending ? 'asc' : 'desc');
    const icon = header.querySelector('i');
    if (icon) icon.className = isAscending ? 'fas fa-sort-up' : 'fas fa-sort-down';

    // Sort rows
    rows.sort((a, b) => {
        let aValue = a.cells[columnIndex]?.textContent?.trim() || '';
        let bValue = b.cells[columnIndex]?.textContent?.trim() || '';

        // Remove currency symbols and commas for number comparison
        const aNum = parseFloat(aValue.replace(/[^\d.-]/g, ''));
        const bNum = parseFloat(bValue.replace(/[^\d.-]/g, ''));

        if (!isNaN(aNum) && !isNaN(bNum)) {
            return isAscending ? aNum - bNum : bNum - aNum;
        }

        return isAscending
            ? aValue.localeCompare(bValue)
            : bValue.localeCompare(aValue);
    });

    // Reorder rows
    rows.forEach(row => tbody.appendChild(row));
}

// Utility function: Format number as currency
function formatCurrency(value) {
    return 'Rs. ' + value.toFixed(2).replace(/\d(?=(\d{3})+\.)/g, '$&,');
}

// Utility function: Format number with commas
function formatNumber(value) {
    return value.toString().replace(/\B(?=(\d{3})+(?!\d))/g, ',');
}

// Utility function: Calculate percentage change
function calculatePercentageChange(oldValue, newValue) {
    return ((newValue - oldValue) / oldValue * 100).toFixed(2);
}

// Watchlist management (for future use)
const WatchlistManager = {
    getWatchlist() {
        return JSON.parse(localStorage.getItem('psx_watchlist') || '[]');
    },

    addToWatchlist(symbol) {
        const watchlist = this.getWatchlist();
        if (!watchlist.includes(symbol)) {
            watchlist.push(symbol);
            localStorage.setItem('psx_watchlist', JSON.stringify(watchlist));
            return true;
        }
        return false;
    },

    removeFromWatchlist(symbol) {
        const watchlist = this.getWatchlist();
        const index = watchlist.indexOf(symbol);
        if (index > -1) {
            watchlist.splice(index, 1);
            localStorage.setItem('psx_watchlist', JSON.stringify(watchlist));
            return true;
        }
        return false;
    },

    isInWatchlist(symbol) {
        return this.getWatchlist().includes(symbol);
    }
};

// Portfolio management (for future use)
const PortfolioManager = {
    getPortfolio() {
        return JSON.parse(localStorage.getItem('psx_portfolio') || '[]');
    },

    addStock(symbol, shares, avgPrice) {
        const portfolio = this.getPortfolio();
        const existing = portfolio.find(item => item.symbol === symbol);

        if (existing) {
            // Update average price
            const totalShares = existing.shares + shares;
            const totalCost = (existing.shares * existing.avgPrice) + (shares * avgPrice);
            existing.shares = totalShares;
            existing.avgPrice = totalCost / totalShares;
        } else {
            portfolio.push({ symbol, shares, avgPrice });
        }

        localStorage.setItem('psx_portfolio', JSON.stringify(portfolio));
    },

    removeStock(symbol) {
        const portfolio = this.getPortfolio().filter(item => item.symbol !== symbol);
        localStorage.setItem('psx_portfolio', JSON.stringify(portfolio));
    },

    updateStock(symbol, shares, avgPrice) {
        const portfolio = this.getPortfolio();
        const item = portfolio.find(item => item.symbol === symbol);
        if (item) {
            item.shares = shares;
            item.avgPrice = avgPrice;
            localStorage.setItem('psx_portfolio', JSON.stringify(portfolio));
        }
    }
};

// Export for use in other scripts
if (typeof module !== 'undefined' && module.exports) {
    module.exports = { WatchlistManager, PortfolioManager };
}
