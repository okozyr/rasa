"""Predefined quicklists for different markets and categories."""


class QuickLists:
    """
    Predefined stock screener quicklists organized by market region and category.

    These map to Yahoo Finance's predefined screener endpoints.
    """

    # Market Activity Quicklists
    ACTIVITY = {
        "most_active": "Most actively traded stocks",
        "day_gainers": "Stocks with biggest gains today",
        "day_losers": "Stocks with biggest losses today",
        "most_shorted_stocks": "Stocks with highest short interest",
    }

    # US Market Quicklists
    US_MARKET = {
        "most_actives": "Most Active US Stocks",
        "day_gainers": "Top US Gainers",
        "day_losers": "Top US Losers",
        "small_cap_gainers": "Small Cap Gainers",
        "undervalued_large_caps": "Undervalued Large Caps",
        "undervalued_growth_stocks": "Undervalued Growth Stocks",
        "growth_technology_stocks": "Growth Technology Stocks",
        "aggressive_small_caps": "Aggressive Small Caps",
        "portfolio_anchors": "Portfolio Anchors",
        "solid_large_growth_funds": "Solid Large Growth Funds",
        "solid_midcap_growth_funds": "Solid Mid-Cap Growth Funds",
        "top_mutual_funds": "Top Mutual Funds",
        "conservative_foreign_funds": "Conservative Foreign Funds",
        "high_yield_bond": "High Yield Bonds",
    }

    # UK Market Quicklists
    UK_MARKET = {
        "day_gainers_gb": "UK Day Gainers",
        "day_losers_gb": "UK Day Losers",
        "most_actives_gb": "UK Most Active",
        "small_cap_gainers_gb": "UK Small Cap Gainers",
    }

    # European Market Quicklists
    EUROPE_MARKET = {
        "day_gainers_de": "Germany Day Gainers",
        "day_losers_de": "Germany Day Losers",
        "most_actives_de": "Germany Most Active",
        "day_gainers_fr": "France Day Gainers",
        "day_losers_fr": "France Day Losers",
        "most_actives_fr": "France Most Active",
        "day_gainers_es": "Spain Day Gainers",
        "day_losers_es": "Spain Day Losers",
        "day_gainers_it": "Italy Day Gainers",
        "day_losers_it": "Italy Day Losers",
    }

    # Asia Pacific Market Quicklists
    ASIA_MARKET = {
        "day_gainers_hk": "Hong Kong Day Gainers",
        "day_losers_hk": "Hong Kong Day Losers",
        "most_actives_hk": "Hong Kong Most Active",
        "day_gainers_in": "India Day Gainers",
        "day_losers_in": "India Day Losers",
        "most_actives_in": "India Most Active",
        "day_gainers_sg": "Singapore Day Gainers",
        "day_losers_sg": "Singapore Day Losers",
        "day_gainers_au": "Australia Day Gainers",
        "day_losers_au": "Australia Day Losers",
        "most_actives_au": "Australia Most Active",
        "day_gainers_nz": "New Zealand Day Gainers",
        "day_losers_nz": "New Zealand Day Losers",
    }

    # Americas Market Quicklists (excluding US)
    AMERICAS_MARKET = {
        "day_gainers_ca": "Canada Day Gainers",
        "day_losers_ca": "Canada Day Losers",
        "most_actives_ca": "Canada Most Active",
        "day_gainers_br": "Brazil Day Gainers",
        "day_losers_br": "Brazil Day Losers",
    }

    # Sector-Specific Quicklists
    SECTORS = {
        "ms_technology": "Technology Sector",
        "ms_healthcare": "Healthcare Sector",
        "ms_financial_services": "Financial Services",
        "ms_consumer_cyclical": "Consumer Cyclical",
        "ms_consumer_defensive": "Consumer Defensive",
        "ms_communication_services": "Communication Services",
        "ms_industrials": "Industrials Sector",
        "ms_basic_materials": "Basic Materials",
        "ms_energy": "Energy Sector",
        "ms_utilities": "Utilities Sector",
        "ms_real_estate": "Real Estate Sector",
    }

    # Crypto and Other Assets
    CRYPTO = {
        "all_cryptocurrencies_us": "All Cryptocurrencies (US)",
    }

    # ETF Quicklists
    ETFS = {
        "top_etfs_us": "Top US ETFs",
    }

    # Mapping of market regions to their quicklists
    MARKETS = {
        "us": US_MARKET,
        "uk": UK_MARKET,
        "europe": EUROPE_MARKET,
        "asia": ASIA_MARKET,
        "americas": AMERICAS_MARKET,
    }

    @classmethod
    def get_all_quicklists(cls) -> dict:
        """Get all available quicklists organized by category."""
        return {
            "activity": cls.ACTIVITY,
            "us": cls.US_MARKET,
            "uk": cls.UK_MARKET,
            "europe": cls.EUROPE_MARKET,
            "asia": cls.ASIA_MARKET,
            "americas": cls.AMERICAS_MARKET,
            "sectors": cls.SECTORS,
            "crypto": cls.CRYPTO,
            "etfs": cls.ETFS,
        }

    @classmethod
    def get_market_quicklists(cls, market: str) -> dict:
        """Get quicklists for a specific market region."""
        market = market.lower()
        if market in cls.MARKETS:
            return cls.MARKETS[market]
        raise ValueError(f"Unknown market: {market}. Available: {list(cls.MARKETS.keys())}")

    @classmethod
    def list_markets(cls) -> list:
        """List all available market regions."""
        return list(cls.MARKETS.keys())

    @classmethod
    def list_categories(cls) -> list:
        """List all available categories."""
        return list(cls.get_all_quicklists().keys())
