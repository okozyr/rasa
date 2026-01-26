# Stock Screener

A Python tool for quickly viewing stocks by market and category using Yahoo Finance data. Built with [yahooquery](https://github.com/dpguthrie/yahooquery) for reliable data access.

## Features

- **Multi-Market Support**: US, UK, Germany, France, Hong Kong, India, Australia, Canada, Brazil, and more
- **Quicklists**: Pre-defined screeners for gainers, losers, most active stocks
- **Sector Filtering**: Technology, Healthcare, Energy, Financial, and other sectors
- **Beautiful CLI**: Rich terminal output with colored tables
- **Python API**: Use directly in your Python code

## Installation

```bash
pip install -r requirements.txt
pip install -e .
```

## Quick Start

### CLI Usage

```bash
# View US top gainers
stock-screener us-gainers -n 10

# View UK most active stocks
stock-screener uk-active -n 15

# View any market with category
stock-screener market us -c gainers -n 10
stock-screener market uk -c losers -n 10
stock-screener market germany -c most_active -n 10

# Compare multiple markets
stock-screener compare us uk germany -c gainers -n 5

# View by sector
stock-screener sector technology -n 15

# View cryptocurrencies
stock-screener crypto -n 20

# List all available quicklists
stock-screener quicklists

# List quicklists for specific market
stock-screener quicklists -m uk

# Run custom screener
stock-screener screen most_actives -n 25
```

### Python API Usage

```python
from stock_screener import StockScreener

# Initialize screener
screener = StockScreener()

# Get US top gainers
df = screener.get_us_gainers(count=10)
print(df)

# Get UK most active stocks
df = screener.get_uk_most_active(count=15)
print(df)

# Get stocks for any market
df = screener.get_market("germany", category="gainers", count=10)
print(df)

# Get sector stocks
df = screener.get_sector("technology", count=20)
print(df)

# Compare multiple markets
results = screener.compare_markets(["us", "uk", "germany"], category="gainers", count=5)
for market, df in results.items():
    print(f"\n{market.upper()}:")
    print(df)

# Run custom screener
df = screener.screen("most_actives", count=25)
print(df)

# List available screeners from Yahoo Finance
print(screener.available_screeners)
```

## Available Markets

| Market | Gainers | Losers | Most Active |
|--------|---------|--------|-------------|
| US | ✅ | ✅ | ✅ |
| UK | ✅ | ✅ | ✅ |
| Germany | ✅ | ✅ | ✅ |
| France | ✅ | ✅ | ✅ |
| Spain | ✅ | ✅ | - |
| Italy | ✅ | ✅ | - |
| Hong Kong | ✅ | ✅ | ✅ |
| India | ✅ | ✅ | ✅ |
| Singapore | ✅ | ✅ | - |
| Australia | ✅ | ✅ | ✅ |
| New Zealand | ✅ | ✅ | - |
| Canada | ✅ | ✅ | ✅ |
| Brazil | ✅ | ✅ | - |

## Available Sectors

- Technology
- Healthcare
- Financial
- Energy
- Consumer (Cyclical)
- Industrials
- Utilities
- Real Estate

## Quicklists Categories

Use `stock-screener quicklists` to see all available pre-defined screeners:

- **Activity**: Most active, day gainers, day losers
- **US Market**: Small cap gainers, undervalued large caps, growth tech
- **UK Market**: UK-specific gainers, losers, most active
- **Europe**: Germany, France, Spain, Italy screeners
- **Asia**: Hong Kong, India, Singapore, Australia, NZ screeners
- **Americas**: Canada, Brazil screeners
- **Sectors**: Technology, Healthcare, Energy, etc.
- **Crypto**: Cryptocurrency screeners
- **ETFs**: Top ETF screeners

## Output Columns

The default summary view includes:

| Column | Description |
|--------|-------------|
| symbol | Stock ticker symbol |
| name | Company short name |
| price | Current market price |
| change | Price change (absolute) |
| change% | Price change (percentage) |
| volume | Trading volume |
| mktCap | Market capitalization |

## Examples

### View US Tech Gainers
```bash
stock-screener sector technology -n 10
```

### Compare US vs UK Markets
```bash
stock-screener compare us uk -c gainers -n 5
```

### Quick Market Overview
```python
from stock_screener import StockScreener

screener = StockScreener()

# Morning market check
print("=== US Market ===")
print(screener.get_us_gainers(5))

print("\n=== UK Market ===")
print(screener.get_uk_gainers(5))

print("\n=== Asia Market ===")
print(screener.get_hong_kong_gainers(5))
```

## Data Source

This tool uses [Yahoo Finance](https://finance.yahoo.com/) data via the [yahooquery](https://github.com/dpguthrie/yahooquery) library. Data is for informational purposes only and should not be used as financial advice.

## License

MIT License
