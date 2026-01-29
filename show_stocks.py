#!/usr/bin/env python3
"""
Stock Lists Display Script
Shows stock data from global markets using Yahoo Finance data.

Usage:
    python show_stocks.py           # Show all lists
    python show_stocks.py --demo    # Show demo data (offline)

For live data, run on a machine with internet access:
    pip install yahooquery pandas tabulate
    python show_stocks.py
"""

import sys
import argparse

# Demo data for offline viewing
DEMO_US_GAINERS = [
    {"symbol": "NVDA", "name": "NVIDIA Corporation", "price": 875.32, "change": 45.67, "change%": 5.51, "volume": 52340000, "mktCap": 2150000000000},
    {"symbol": "SMCI", "name": "Super Micro Computer", "price": 925.45, "change": 42.30, "change%": 4.79, "volume": 8650000, "mktCap": 54000000000},
    {"symbol": "AMD", "name": "Advanced Micro Devices", "price": 178.23, "change": 7.89, "change%": 4.63, "volume": 45200000, "mktCap": 288000000000},
    {"symbol": "META", "name": "Meta Platforms Inc", "price": 505.67, "change": 18.45, "change%": 3.79, "volume": 18900000, "mktCap": 1280000000000},
    {"symbol": "MARA", "name": "Marathon Digital Holdings", "price": 24.56, "change": 0.87, "change%": 3.67, "volume": 32100000, "mktCap": 6800000000},
    {"symbol": "COIN", "name": "Coinbase Global Inc", "price": 245.78, "change": 8.23, "change%": 3.47, "volume": 9870000, "mktCap": 62000000000},
    {"symbol": "PLTR", "name": "Palantir Technologies", "price": 24.89, "change": 0.78, "change%": 3.24, "volume": 56700000, "mktCap": 54000000000},
    {"symbol": "TSLA", "name": "Tesla Inc", "price": 256.78, "change": 7.45, "change%": 2.99, "volume": 98700000, "mktCap": 816000000000},
    {"symbol": "GOOGL", "name": "Alphabet Inc", "price": 156.89, "change": 4.23, "change%": 2.77, "volume": 32100000, "mktCap": 1960000000000},
    {"symbol": "MSFT", "name": "Microsoft Corporation", "price": 425.67, "change": 10.45, "change%": 2.52, "volume": 21300000, "mktCap": 3160000000000},
]

DEMO_US_LOSERS = [
    {"symbol": "MRNA", "name": "Moderna Inc", "price": 92.34, "change": -8.67, "change%": -8.59, "volume": 12400000, "mktCap": 35600000000},
    {"symbol": "BABA", "name": "Alibaba Group", "price": 78.45, "change": -5.23, "change%": -6.25, "volume": 18900000, "mktCap": 195000000000},
    {"symbol": "NIO", "name": "NIO Inc", "price": 5.67, "change": -0.34, "change%": -5.66, "volume": 67800000, "mktCap": 11200000000},
    {"symbol": "RIVN", "name": "Rivian Automotive", "price": 12.34, "change": -0.67, "change%": -5.15, "volume": 34500000, "mktCap": 12400000000},
    {"symbol": "LCID", "name": "Lucid Group Inc", "price": 3.45, "change": -0.17, "change%": -4.70, "volume": 45600000, "mktCap": 7900000000},
    {"symbol": "SNAP", "name": "Snap Inc", "price": 15.23, "change": -0.67, "change%": -4.21, "volume": 23400000, "mktCap": 25600000000},
    {"symbol": "ROKU", "name": "Roku Inc", "price": 67.89, "change": -2.78, "change%": -3.93, "volume": 4560000, "mktCap": 9700000000},
    {"symbol": "HOOD", "name": "Robinhood Markets", "price": 18.56, "change": -0.67, "change%": -3.48, "volume": 12300000, "mktCap": 16200000000},
    {"symbol": "PYPL", "name": "PayPal Holdings", "price": 67.89, "change": -2.34, "change%": -3.33, "volume": 15600000, "mktCap": 72400000000},
    {"symbol": "DKNG", "name": "DraftKings Inc", "price": 42.56, "change": -1.34, "change%": -3.05, "volume": 8970000, "mktCap": 19800000000},
]

DEMO_US_ACTIVE = [
    {"symbol": "TSLA", "name": "Tesla Inc", "price": 256.78, "change": 7.45, "change%": 2.99, "volume": 98700000, "mktCap": 816000000000},
    {"symbol": "NVDA", "name": "NVIDIA Corporation", "price": 875.32, "change": 45.67, "change%": 5.51, "volume": 52340000, "mktCap": 2150000000000},
    {"symbol": "NIO", "name": "NIO Inc", "price": 5.67, "change": -0.34, "change%": -5.66, "volume": 67800000, "mktCap": 11200000000},
    {"symbol": "PLTR", "name": "Palantir Technologies", "price": 24.89, "change": 0.78, "change%": 3.24, "volume": 56700000, "mktCap": 54000000000},
    {"symbol": "AMD", "name": "Advanced Micro Devices", "price": 178.23, "change": 7.89, "change%": 4.63, "volume": 45200000, "mktCap": 288000000000},
    {"symbol": "LCID", "name": "Lucid Group Inc", "price": 3.45, "change": -0.17, "change%": -4.70, "volume": 45600000, "mktCap": 7900000000},
    {"symbol": "AAPL", "name": "Apple Inc", "price": 189.45, "change": 2.34, "change%": 1.25, "volume": 42300000, "mktCap": 2940000000000},
    {"symbol": "RIVN", "name": "Rivian Automotive", "price": 12.34, "change": -0.67, "change%": -5.15, "volume": 34500000, "mktCap": 12400000000},
    {"symbol": "MARA", "name": "Marathon Digital Holdings", "price": 24.56, "change": 0.87, "change%": 3.67, "volume": 32100000, "mktCap": 6800000000},
    {"symbol": "GOOGL", "name": "Alphabet Inc", "price": 156.89, "change": 4.23, "change%": 2.77, "volume": 32100000, "mktCap": 1960000000000},
]

DEMO_TECH = [
    {"symbol": "AAPL", "name": "Apple Inc", "price": 189.45, "change": 2.34, "change%": 1.25, "volume": 42300000, "mktCap": 2940000000000},
    {"symbol": "MSFT", "name": "Microsoft Corporation", "price": 425.67, "change": 10.45, "change%": 2.52, "volume": 21300000, "mktCap": 3160000000000},
    {"symbol": "NVDA", "name": "NVIDIA Corporation", "price": 875.32, "change": 45.67, "change%": 5.51, "volume": 52340000, "mktCap": 2150000000000},
    {"symbol": "GOOGL", "name": "Alphabet Inc", "price": 156.89, "change": 4.23, "change%": 2.77, "volume": 32100000, "mktCap": 1960000000000},
    {"symbol": "META", "name": "Meta Platforms Inc", "price": 505.67, "change": 18.45, "change%": 3.79, "volume": 18900000, "mktCap": 1280000000000},
    {"symbol": "AVGO", "name": "Broadcom Inc", "price": 1456.78, "change": 34.56, "change%": 2.43, "volume": 2340000, "mktCap": 680000000000},
    {"symbol": "ORCL", "name": "Oracle Corporation", "price": 145.67, "change": 3.45, "change%": 2.43, "volume": 8760000, "mktCap": 398000000000},
    {"symbol": "CRM", "name": "Salesforce Inc", "price": 289.45, "change": 5.67, "change%": 2.00, "volume": 5430000, "mktCap": 279000000000},
    {"symbol": "AMD", "name": "Advanced Micro Devices", "price": 178.23, "change": 7.89, "change%": 4.63, "volume": 45200000, "mktCap": 288000000000},
    {"symbol": "ADBE", "name": "Adobe Inc", "price": 567.89, "change": 8.90, "change%": 1.59, "volume": 2890000, "mktCap": 254000000000},
]

DEMO_CRYPTO = [
    {"symbol": "BTC-USD", "name": "Bitcoin USD", "price": 67234.56, "change": 1234.56, "change%": 1.87, "volume": 32456000000, "mktCap": 1320000000000},
    {"symbol": "ETH-USD", "name": "Ethereum USD", "price": 3456.78, "change": 89.23, "change%": 2.65, "volume": 18900000000, "mktCap": 415000000000},
    {"symbol": "BNB-USD", "name": "BNB USD", "price": 567.89, "change": 12.34, "change%": 2.22, "volume": 1890000000, "mktCap": 86000000000},
    {"symbol": "SOL-USD", "name": "Solana USD", "price": 178.45, "change": 8.67, "change%": 5.11, "volume": 4560000000, "mktCap": 78000000000},
    {"symbol": "XRP-USD", "name": "XRP USD", "price": 0.5678, "change": 0.0234, "change%": 4.30, "volume": 2340000000, "mktCap": 31000000000},
    {"symbol": "DOGE-USD", "name": "Dogecoin USD", "price": 0.1567, "change": 0.0089, "change%": 6.02, "volume": 1230000000, "mktCap": 22400000000},
    {"symbol": "ADA-USD", "name": "Cardano USD", "price": 0.4567, "change": 0.0123, "change%": 2.77, "volume": 567000000, "mktCap": 16100000000},
    {"symbol": "AVAX-USD", "name": "Avalanche USD", "price": 38.90, "change": 1.23, "change%": 3.27, "volume": 456000000, "mktCap": 15200000000},
    {"symbol": "LINK-USD", "name": "Chainlink USD", "price": 18.45, "change": 0.67, "change%": 3.77, "volume": 345000000, "mktCap": 10800000000},
    {"symbol": "DOT-USD", "name": "Polkadot USD", "price": 7.89, "change": 0.23, "change%": 3.00, "volume": 234000000, "mktCap": 10500000000},
]


def format_number(num):
    """Format large numbers with K/M/B suffixes."""
    if num >= 1_000_000_000_000:
        return f"${num/1_000_000_000_000:.2f}T"
    elif num >= 1_000_000_000:
        return f"${num/1_000_000_000:.2f}B"
    elif num >= 1_000_000:
        return f"{num/1_000_000:.1f}M"
    elif num >= 1_000:
        return f"{num/1_000:.1f}K"
    return str(int(num))


def print_table(data, title):
    """Print a formatted stock table."""
    print(f"\n {title}")
    print("-" * 100)

    # Header
    print(f"{'Symbol':<10} {'Name':<30} {'Price':>12} {'Change':>10} {'Change%':>10} {'Volume':>12} {'Mkt Cap':>12}")
    print("-" * 100)

    # Rows
    for row in data:
        symbol = row['symbol']
        name = row['name'][:28]  # Truncate long names
        price = f"${row['price']:,.2f}"
        change = row['change']
        change_str = f"{'+' if change >= 0 else ''}{change:.2f}"
        change_pct = row['change%']
        change_pct_str = f"{'+' if change_pct >= 0 else ''}{change_pct:.2f}%"
        volume = format_number(row['volume'])
        mktcap = format_number(row['mktCap'])

        # Color indicator
        indicator = "" if change >= 0 else ""

        print(f"{symbol:<10} {name:<30} {price:>12} {change_str:>10} {indicator}{change_pct_str:>9} {volume:>12} {mktcap:>12}")


def show_demo():
    """Show demo stock lists."""
    print("=" * 100)
    print("                           STOCK LISTS - GLOBAL MARKETS (DEMO DATA)")
    print("=" * 100)

    print_table(DEMO_US_GAINERS, "US TOP GAINERS")
    print_table(DEMO_US_LOSERS, "US TOP LOSERS")
    print_table(DEMO_US_ACTIVE, "US MOST ACTIVE")
    print_table(DEMO_TECH, "TECHNOLOGY SECTOR")
    print_table(DEMO_CRYPTO, "CRYPTOCURRENCY")

    print("\n" + "=" * 100)
    print(" DEMO DATA - For live data, run on a machine with internet access")
    print(" Install: pip install yahooquery pandas tabulate")
    print(" Run:     python show_stocks.py")
    print("=" * 100)


def show_live():
    """Show live stock data from Yahoo Finance."""
    try:
        sys.path.insert(0, '/home/user/rasa')
        from stock_screener import StockScreener
        from tabulate import tabulate
        import pandas as pd
    except ImportError as e:
        print(f"Error: Missing dependencies. Install with: pip install yahooquery pandas tabulate")
        print(f"Details: {e}")
        return

    screener = StockScreener()

    print("=" * 80)
    print("                    STOCK LISTS - GLOBAL MARKETS (LIVE)")
    print("=" * 80)

    sections = [
        ("US TOP GAINERS", lambda: screener.get_us_gainers(count=10)),
        ("US TOP LOSERS", lambda: screener.get_us_losers(count=10)),
        ("US MOST ACTIVE", lambda: screener.get_us_most_active(count=10)),
        ("TECHNOLOGY SECTOR", lambda: screener.get_sector("technology", count=10)),
        ("CRYPTOCURRENCY", lambda: screener.get_crypto(count=10)),
    ]

    for title, fetch_func in sections:
        print(f"\n {title}")
        print("-" * 80)
        try:
            df = fetch_func()
            if not df.empty:
                print(tabulate(df, headers='keys', tablefmt='simple', showindex=False, floatfmt='.2f'))
            else:
                print("No data available")
        except Exception as e:
            print(f"Error: {e}")

    print("\n" + "=" * 80)
    print("Data source: Yahoo Finance")
    print("=" * 80)


def main():
    parser = argparse.ArgumentParser(description="Display stock lists from global markets")
    parser.add_argument('--demo', action='store_true', help="Show demo data (no internet required)")
    parser.add_argument('--live', action='store_true', help="Show live data from Yahoo Finance")
    args = parser.parse_args()

    if args.demo or (not args.live):
        # Default to demo mode
        show_demo()
    else:
        show_live()


if __name__ == "__main__":
    main()
