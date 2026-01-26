#!/usr/bin/env python3
"""
Basic usage examples for Stock Screener.

This script demonstrates how to use the Stock Screener library
to view stocks from different markets.
"""

from stock_screener import StockScreener, QuickLists


def main():
    # Initialize the screener
    screener = StockScreener()

    print("=" * 60)
    print("STOCK SCREENER - BASIC USAGE EXAMPLES")
    print("=" * 60)

    # Example 1: US Market Gainers
    print("\n📈 US TOP GAINERS (Top 5)")
    print("-" * 40)
    df = screener.get_us_gainers(count=5)
    print(df.to_string(index=False))

    # Example 2: US Market Losers
    print("\n📉 US TOP LOSERS (Top 5)")
    print("-" * 40)
    df = screener.get_us_losers(count=5)
    print(df.to_string(index=False))

    # Example 3: UK Market
    print("\n🇬🇧 UK TOP GAINERS (Top 5)")
    print("-" * 40)
    df = screener.get_uk_gainers(count=5)
    print(df.to_string(index=False))

    # Example 4: Using get_market() for any market
    print("\n🇩🇪 GERMANY MOST ACTIVE (Top 5)")
    print("-" * 40)
    df = screener.get_market("germany", category="most_active", count=5)
    print(df.to_string(index=False))

    # Example 5: Technology Sector
    print("\n💻 TECHNOLOGY SECTOR (Top 5)")
    print("-" * 40)
    df = screener.get_sector("technology", count=5)
    print(df.to_string(index=False))

    # Example 6: Compare Multiple Markets
    print("\n🌍 MARKET COMPARISON - GAINERS")
    print("-" * 40)
    markets = ["us", "uk", "germany"]
    results = screener.compare_markets(markets, category="gainers", count=3)
    for market, df in results.items():
        print(f"\n{market.upper()}:")
        print(df.to_string(index=False))

    # Example 7: List available quicklists
    print("\n📋 AVAILABLE QUICKLISTS")
    print("-" * 40)
    print("Markets:", QuickLists.list_markets())
    print("Categories:", QuickLists.list_categories())

    # Example 8: Running a custom screener
    print("\n🔍 CUSTOM SCREENER: small_cap_gainers")
    print("-" * 40)
    df = screener.screen_summary("small_cap_gainers", count=5)
    print(df.to_string(index=False))


if __name__ == "__main__":
    main()
