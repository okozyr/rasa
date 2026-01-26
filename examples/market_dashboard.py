#!/usr/bin/env python3
"""
Market Dashboard Example.

This script creates a simple market dashboard showing
real-time data from multiple global markets.
"""

from stock_screener import StockScreener


def print_section(title: str, df, max_rows: int = 10):
    """Print a formatted section."""
    print(f"\n{'='*60}")
    print(f"  {title}")
    print(f"{'='*60}")

    if df.empty:
        print("  No data available")
        return

    # Format and print
    for idx, row in df.head(max_rows).iterrows():
        symbol = row.get("symbol", "N/A")
        name = str(row.get("name", "N/A"))[:25]
        price = row.get("price", 0)
        change_pct = row.get("change%", 0)

        # Color indicator
        indicator = "🟢" if change_pct > 0 else "🔴" if change_pct < 0 else "⚪"

        print(f"  {indicator} {symbol:8} {name:25} ${price:>10,.2f}  {change_pct:>+7.2f}%")


def main():
    screener = StockScreener()

    print("\n" + "🌐 " * 20)
    print("       GLOBAL MARKET DASHBOARD")
    print("🌐 " * 20)

    # US Markets
    print_section("🇺🇸 US TOP GAINERS", screener.get_us_gainers(5))
    print_section("🇺🇸 US TOP LOSERS", screener.get_us_losers(5))
    print_section("🇺🇸 US MOST ACTIVE", screener.get_us_most_active(5))

    # European Markets
    print_section("🇬🇧 UK TOP GAINERS", screener.get_uk_gainers(5))
    print_section("🇩🇪 GERMANY TOP GAINERS", screener.get_germany_gainers(5))

    # Asian Markets
    print_section("🇭🇰 HONG KONG TOP GAINERS", screener.get_hong_kong_gainers(5))
    print_section("🇮🇳 INDIA TOP GAINERS", screener.get_india_gainers(5))

    # Americas
    print_section("🇨🇦 CANADA TOP GAINERS", screener.get_canada_gainers(5))

    print("\n" + "=" * 60)
    print("  Dashboard complete!")
    print("=" * 60 + "\n")


if __name__ == "__main__":
    main()
