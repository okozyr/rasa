"""Core stock screener functionality using yahooquery."""

from typing import Optional, Union
import pandas as pd

try:
    from yahooquery import Screener
except ImportError:
    raise ImportError("Please install yahooquery: pip install yahooquery")

from .quicklists import QuickLists


class StockScreener:
    """
    Stock Screener for quickly viewing stocks by market and category.

    Uses Yahoo Finance's predefined screeners via yahooquery library.

    Example:
        >>> screener = StockScreener()
        >>> df = screener.get_us_gainers(count=10)
        >>> df = screener.get_uk_most_active(count=20)
        >>> df = screener.screen("most_actives", count=25)
    """

    # Columns to display by default
    DEFAULT_COLUMNS = [
        "symbol",
        "shortName",
        "regularMarketPrice",
        "regularMarketChange",
        "regularMarketChangePercent",
        "regularMarketVolume",
        "marketCap",
    ]

    # Alternative column names mapping
    COLUMN_ALIASES = {
        "regularMarketPrice": "price",
        "shortName": "name",
        "regularMarketChange": "change",
        "regularMarketChangePercent": "change%",
        "regularMarketVolume": "volume",
        "marketCap": "mktCap",
    }

    def __init__(self):
        """Initialize the stock screener."""
        self._screener = Screener()
        self._quicklists = QuickLists()

    @property
    def available_screeners(self) -> list:
        """Get list of all available screener IDs from Yahoo Finance."""
        return self._screener.available_screeners

    def screen(
        self,
        screener_id: Union[str, list],
        count: int = 25,
        columns: Optional[list] = None,
    ) -> pd.DataFrame:
        """
        Run a screener and return results as DataFrame.

        Args:
            screener_id: Screener identifier(s) - single string or list
            count: Number of results to return (max 250)
            columns: Specific columns to include (None = all)

        Returns:
            pandas.DataFrame with screener results
        """
        if isinstance(screener_id, str):
            screener_id = [screener_id]

        try:
            result = self._screener.get_screeners(screener_id, count=count)
        except Exception as e:
            raise RuntimeError(f"Failed to fetch screener data: {e}")

        if result is None or (isinstance(result, dict) and "error" in result):
            return pd.DataFrame()

        # Convert to DataFrame if needed
        if isinstance(result, dict):
            # Extract quotes from each screener result
            all_quotes = []
            for key, value in result.items():
                if isinstance(value, dict) and "quotes" in value:
                    quotes = value["quotes"]
                    for q in quotes:
                        q["_screener"] = key
                    all_quotes.extend(quotes)
            if all_quotes:
                result = pd.DataFrame(all_quotes)
            else:
                return pd.DataFrame()

        if columns and isinstance(result, pd.DataFrame):
            available_cols = [c for c in columns if c in result.columns]
            result = result[available_cols]

        return result

    def screen_summary(
        self,
        screener_id: str,
        count: int = 25,
    ) -> pd.DataFrame:
        """
        Run a screener and return a summarized view with key columns.

        Args:
            screener_id: Screener identifier
            count: Number of results to return

        Returns:
            pandas.DataFrame with summarized results
        """
        df = self.screen(screener_id, count=count)

        if df.empty:
            return df

        # Select and rename columns for cleaner output
        available_cols = [c for c in self.DEFAULT_COLUMNS if c in df.columns]
        df = df[available_cols].copy()

        # Rename columns for better readability
        rename_map = {k: v for k, v in self.COLUMN_ALIASES.items() if k in df.columns}
        df = df.rename(columns=rename_map)

        return df

    # ==================== US Market Methods ====================

    def get_us_most_active(self, count: int = 25) -> pd.DataFrame:
        """Get most actively traded US stocks."""
        return self.screen_summary("most_actives", count)

    def get_us_gainers(self, count: int = 25) -> pd.DataFrame:
        """Get top US stock gainers of the day."""
        return self.screen_summary("day_gainers", count)

    def get_us_losers(self, count: int = 25) -> pd.DataFrame:
        """Get top US stock losers of the day."""
        return self.screen_summary("day_losers", count)

    def get_us_small_cap_gainers(self, count: int = 25) -> pd.DataFrame:
        """Get US small cap gainers."""
        return self.screen_summary("small_cap_gainers", count)

    def get_us_undervalued_large_caps(self, count: int = 25) -> pd.DataFrame:
        """Get potentially undervalued US large cap stocks."""
        return self.screen_summary("undervalued_large_caps", count)

    def get_us_growth_tech(self, count: int = 25) -> pd.DataFrame:
        """Get US growth technology stocks."""
        return self.screen_summary("growth_technology_stocks", count)

    # ==================== UK Market Methods ====================

    def get_uk_most_active(self, count: int = 25) -> pd.DataFrame:
        """Get most actively traded UK stocks."""
        return self.screen_summary("most_actives_gb", count)

    def get_uk_gainers(self, count: int = 25) -> pd.DataFrame:
        """Get top UK stock gainers of the day."""
        return self.screen_summary("day_gainers_gb", count)

    def get_uk_losers(self, count: int = 25) -> pd.DataFrame:
        """Get top UK stock losers of the day."""
        return self.screen_summary("day_losers_gb", count)

    # ==================== Europe Market Methods ====================

    def get_germany_most_active(self, count: int = 25) -> pd.DataFrame:
        """Get most actively traded German stocks."""
        return self.screen_summary("most_actives_de", count)

    def get_germany_gainers(self, count: int = 25) -> pd.DataFrame:
        """Get top German stock gainers."""
        return self.screen_summary("day_gainers_de", count)

    def get_france_gainers(self, count: int = 25) -> pd.DataFrame:
        """Get top French stock gainers."""
        return self.screen_summary("day_gainers_fr", count)

    # ==================== Asia Market Methods ====================

    def get_hong_kong_most_active(self, count: int = 25) -> pd.DataFrame:
        """Get most actively traded Hong Kong stocks."""
        return self.screen_summary("most_actives_hk", count)

    def get_hong_kong_gainers(self, count: int = 25) -> pd.DataFrame:
        """Get top Hong Kong stock gainers."""
        return self.screen_summary("day_gainers_hk", count)

    def get_india_most_active(self, count: int = 25) -> pd.DataFrame:
        """Get most actively traded Indian stocks."""
        return self.screen_summary("most_actives_in", count)

    def get_india_gainers(self, count: int = 25) -> pd.DataFrame:
        """Get top Indian stock gainers."""
        return self.screen_summary("day_gainers_in", count)

    def get_australia_gainers(self, count: int = 25) -> pd.DataFrame:
        """Get top Australian stock gainers."""
        return self.screen_summary("day_gainers_au", count)

    # ==================== Other Markets ====================

    def get_canada_most_active(self, count: int = 25) -> pd.DataFrame:
        """Get most actively traded Canadian stocks."""
        return self.screen_summary("most_actives_ca", count)

    def get_canada_gainers(self, count: int = 25) -> pd.DataFrame:
        """Get top Canadian stock gainers."""
        return self.screen_summary("day_gainers_ca", count)

    # ==================== Sector Methods ====================

    def get_sector(self, sector: str, count: int = 25) -> pd.DataFrame:
        """
        Get stocks for a specific sector.

        Args:
            sector: Sector name (technology, healthcare, energy, etc.)
            count: Number of results

        Returns:
            DataFrame with sector stocks
        """
        sector_map = {
            "technology": "ms_technology",
            "healthcare": "ms_healthcare",
            "financial": "ms_financial_services",
            "energy": "ms_energy",
            "consumer": "ms_consumer_cyclical",
            "industrials": "ms_industrials",
            "utilities": "ms_utilities",
            "real_estate": "ms_real_estate",
        }

        screener_id = sector_map.get(sector.lower())
        if not screener_id:
            raise ValueError(f"Unknown sector: {sector}. Available: {list(sector_map.keys())}")

        return self.screen_summary(screener_id, count)

    # ==================== Crypto ====================

    def get_crypto(self, count: int = 25) -> pd.DataFrame:
        """Get cryptocurrency data."""
        return self.screen_summary("all_cryptocurrencies_us", count)

    # ==================== Generic Market Method ====================

    def get_market(
        self,
        market: str,
        category: str = "gainers",
        count: int = 25,
    ) -> pd.DataFrame:
        """
        Get stocks for a specific market and category.

        Args:
            market: Market region (us, uk, germany, france, hong_kong, india, etc.)
            category: Category (gainers, losers, most_active)
            count: Number of results

        Returns:
            DataFrame with market data
        """
        market_codes = {
            "us": "",
            "uk": "_gb",
            "germany": "_de",
            "france": "_fr",
            "spain": "_es",
            "italy": "_it",
            "hong_kong": "_hk",
            "india": "_in",
            "singapore": "_sg",
            "australia": "_au",
            "new_zealand": "_nz",
            "canada": "_ca",
            "brazil": "_br",
        }

        category_map = {
            "gainers": "day_gainers",
            "losers": "day_losers",
            "most_active": "most_actives",
        }

        market = market.lower()
        category = category.lower()

        if market not in market_codes:
            raise ValueError(f"Unknown market: {market}. Available: {list(market_codes.keys())}")

        if category not in category_map:
            raise ValueError(f"Unknown category: {category}. Available: {list(category_map.keys())}")

        suffix = market_codes[market]
        screener_id = f"{category_map[category]}{suffix}"

        return self.screen_summary(screener_id, count)

    # ==================== Utility Methods ====================

    def list_quicklists(self, market: Optional[str] = None) -> dict:
        """
        List available quicklists.

        Args:
            market: Optional market filter (us, uk, europe, asia, americas)

        Returns:
            Dictionary of available quicklists
        """
        if market:
            return self._quicklists.get_market_quicklists(market)
        return self._quicklists.get_all_quicklists()

    def compare_markets(
        self,
        markets: list,
        category: str = "gainers",
        count: int = 10,
    ) -> dict:
        """
        Compare multiple markets side by side.

        Args:
            markets: List of market names
            category: Category to compare (gainers, losers, most_active)
            count: Number of results per market

        Returns:
            Dictionary with market name as key and DataFrame as value
        """
        results = {}
        for market in markets:
            try:
                results[market] = self.get_market(market, category, count)
            except (ValueError, RuntimeError) as e:
                results[market] = pd.DataFrame({"error": [str(e)]})
        return results
