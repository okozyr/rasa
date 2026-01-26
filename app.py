"""
Stock Screener Web Dashboard

A Streamlit-based web interface for viewing stocks across global markets.
Run with: streamlit run app.py
"""

import streamlit as st
import pandas as pd
from stock_screener import StockScreener, QuickLists

# Page config
st.set_page_config(
    page_title="Stock Screener",
    page_icon="📈",
    layout="wide",
    initial_sidebar_state="expanded"
)

# Custom CSS for better styling
st.markdown("""
<style>
    .stMetric {
        background-color: #f0f2f6;
        padding: 10px;
        border-radius: 5px;
    }
    .positive { color: #00c853; }
    .negative { color: #ff1744; }
    div[data-testid="stMetricValue"] {
        font-size: 24px;
    }
</style>
""", unsafe_allow_html=True)


@st.cache_resource
def get_screener():
    """Cache the screener instance."""
    return StockScreener()


@st.cache_data(ttl=300)  # Cache for 5 minutes
def fetch_market_data(market: str, category: str, count: int):
    """Fetch market data with caching."""
    screener = get_screener()
    try:
        return screener.get_market(market, category, count)
    except Exception as e:
        st.error(f"Error fetching data: {e}")
        return pd.DataFrame()


@st.cache_data(ttl=300)
def fetch_sector_data(sector: str, count: int):
    """Fetch sector data with caching."""
    screener = get_screener()
    try:
        return screener.get_sector(sector, count)
    except Exception as e:
        st.error(f"Error fetching sector data: {e}")
        return pd.DataFrame()


@st.cache_data(ttl=300)
def fetch_crypto_data(count: int):
    """Fetch crypto data with caching."""
    screener = get_screener()
    try:
        return screener.get_crypto(count)
    except Exception as e:
        st.error(f"Error fetching crypto data: {e}")
        return pd.DataFrame()


def format_change(val):
    """Format change values with color."""
    if pd.isna(val):
        return "N/A"
    if val > 0:
        return f"🟢 +{val:.2f}%"
    elif val < 0:
        return f"🔴 {val:.2f}%"
    return f"⚪ {val:.2f}%"


def format_volume(val):
    """Format volume with K/M/B suffixes."""
    if pd.isna(val):
        return "N/A"
    if val >= 1_000_000_000:
        return f"{val/1_000_000_000:.1f}B"
    elif val >= 1_000_000:
        return f"{val/1_000_000:.1f}M"
    elif val >= 1_000:
        return f"{val/1_000:.1f}K"
    return str(int(val))


def format_market_cap(val):
    """Format market cap with suffixes."""
    if pd.isna(val):
        return "N/A"
    if val >= 1_000_000_000_000:
        return f"${val/1_000_000_000_000:.2f}T"
    elif val >= 1_000_000_000:
        return f"${val/1_000_000_000:.2f}B"
    elif val >= 1_000_000:
        return f"${val/1_000_000:.2f}M"
    return f"${val:,.0f}"


def display_stock_table(df: pd.DataFrame):
    """Display a formatted stock table."""
    if df.empty:
        st.warning("No data available")
        return

    # Create a display dataframe
    display_df = df.copy()

    # Rename columns for display
    column_rename = {
        "symbol": "Symbol",
        "name": "Company",
        "price": "Price",
        "change": "Change",
        "change%": "Change %",
        "volume": "Volume",
        "mktCap": "Market Cap"
    }

    for old, new in column_rename.items():
        if old in display_df.columns:
            display_df = display_df.rename(columns={old: new})

    # Format specific columns
    if "Change %" in display_df.columns:
        display_df["Change %"] = display_df["Change %"].apply(format_change)

    if "Volume" in display_df.columns:
        display_df["Volume"] = display_df["Volume"].apply(format_volume)

    if "Market Cap" in display_df.columns:
        display_df["Market Cap"] = display_df["Market Cap"].apply(format_market_cap)

    if "Price" in display_df.columns:
        display_df["Price"] = display_df["Price"].apply(
            lambda x: f"${x:,.2f}" if pd.notna(x) else "N/A"
        )

    if "Change" in display_df.columns:
        display_df["Change"] = display_df["Change"].apply(
            lambda x: f"{x:+,.2f}" if pd.notna(x) else "N/A"
        )

    # Display as dataframe
    st.dataframe(
        display_df,
        use_container_width=True,
        hide_index=True,
        height=min(len(display_df) * 40 + 50, 600)
    )


def main():
    # Sidebar
    st.sidebar.title("📈 Stock Screener")
    st.sidebar.markdown("---")

    # View selection
    view = st.sidebar.radio(
        "Select View",
        ["🌍 Market Overview", "🔍 Single Market", "⚖️ Compare Markets", "🏭 Sectors", "₿ Crypto"],
        index=0
    )

    st.sidebar.markdown("---")

    # Market options
    markets = {
        "🇺🇸 United States": "us",
        "🇬🇧 United Kingdom": "uk",
        "🇩🇪 Germany": "germany",
        "🇫🇷 France": "france",
        "🇭🇰 Hong Kong": "hong_kong",
        "🇮🇳 India": "india",
        "🇦🇺 Australia": "australia",
        "🇨🇦 Canada": "canada",
        "🇧🇷 Brazil": "brazil",
        "🇸🇬 Singapore": "singapore",
    }

    categories = {
        "📈 Top Gainers": "gainers",
        "📉 Top Losers": "losers",
        "🔥 Most Active": "most_active"
    }

    sectors = {
        "💻 Technology": "technology",
        "🏥 Healthcare": "healthcare",
        "🏦 Financial": "financial",
        "⚡ Energy": "energy",
        "🛒 Consumer": "consumer",
        "🏭 Industrials": "industrials",
        "💡 Utilities": "utilities",
        "🏠 Real Estate": "real_estate"
    }

    # Main content based on view
    if view == "🌍 Market Overview":
        st.title("🌍 Global Market Overview")
        st.markdown("Quick snapshot of major markets worldwide")

        # Settings
        col1, col2 = st.columns([1, 3])
        with col1:
            category_label = st.selectbox("Category", list(categories.keys()), index=0)
            category = categories[category_label]
            count = st.slider("Stocks per market", 3, 10, 5)

        st.markdown("---")

        # Display markets in grid
        overview_markets = ["us", "uk", "germany", "hong_kong", "india", "canada"]
        market_labels = {v: k for k, v in markets.items()}

        cols = st.columns(2)
        for idx, market in enumerate(overview_markets):
            with cols[idx % 2]:
                label = market_labels.get(market, market.upper())
                st.subheader(label)
                with st.spinner(f"Loading {market}..."):
                    df = fetch_market_data(market, category, count)
                    display_stock_table(df)

    elif view == "🔍 Single Market":
        st.title("🔍 Single Market View")

        col1, col2, col3 = st.columns(3)
        with col1:
            market_label = st.selectbox("Select Market", list(markets.keys()))
            market = markets[market_label]
        with col2:
            category_label = st.selectbox("Category", list(categories.keys()))
            category = categories[category_label]
        with col3:
            count = st.slider("Number of stocks", 5, 50, 25)

        st.markdown("---")

        if st.button("🔄 Refresh Data", type="primary"):
            st.cache_data.clear()

        with st.spinner("Loading data..."):
            df = fetch_market_data(market, category, count)

        st.subheader(f"{market_label} - {category_label}")
        display_stock_table(df)

        # Summary metrics
        if not df.empty and "change%" in df.columns:
            st.markdown("---")
            st.subheader("Summary")
            mcol1, mcol2, mcol3, mcol4 = st.columns(4)

            with mcol1:
                st.metric("Total Stocks", len(df))
            with mcol2:
                avg_change = df["change%"].mean()
                st.metric("Avg Change %", f"{avg_change:.2f}%")
            with mcol3:
                if "volume" in df.columns:
                    total_vol = df["volume"].sum()
                    st.metric("Total Volume", format_volume(total_vol))
            with mcol4:
                if "mktCap" in df.columns:
                    total_cap = df["mktCap"].sum()
                    st.metric("Total Market Cap", format_market_cap(total_cap))

    elif view == "⚖️ Compare Markets":
        st.title("⚖️ Compare Markets")

        col1, col2, col3 = st.columns(3)
        with col1:
            selected_markets = st.multiselect(
                "Select Markets to Compare",
                list(markets.keys()),
                default=["🇺🇸 United States", "🇬🇧 United Kingdom"]
            )
        with col2:
            category_label = st.selectbox("Category", list(categories.keys()))
            category = categories[category_label]
        with col3:
            count = st.slider("Stocks per market", 3, 15, 5)

        st.markdown("---")

        if selected_markets:
            cols = st.columns(len(selected_markets))
            for idx, market_label in enumerate(selected_markets):
                market = markets[market_label]
                with cols[idx]:
                    st.subheader(market_label)
                    with st.spinner(f"Loading {market}..."):
                        df = fetch_market_data(market, category, count)
                        display_stock_table(df)
        else:
            st.info("Please select at least one market to compare")

    elif view == "🏭 Sectors":
        st.title("🏭 Sector Analysis")

        col1, col2 = st.columns([1, 2])
        with col1:
            sector_label = st.selectbox("Select Sector", list(sectors.keys()))
            sector = sectors[sector_label]
            count = st.slider("Number of stocks", 5, 50, 20)

        st.markdown("---")

        with st.spinner(f"Loading {sector_label} sector..."):
            df = fetch_sector_data(sector, count)

        st.subheader(f"{sector_label} Sector")
        display_stock_table(df)

    elif view == "₿ Crypto":
        st.title("₿ Cryptocurrency")

        count = st.slider("Number of cryptocurrencies", 5, 50, 20)

        st.markdown("---")

        with st.spinner("Loading crypto data..."):
            df = fetch_crypto_data(count)

        display_stock_table(df)

    # Footer
    st.sidebar.markdown("---")
    st.sidebar.caption("Data from Yahoo Finance")
    st.sidebar.caption("Updates every 5 minutes")

    if st.sidebar.button("🔄 Clear Cache & Refresh"):
        st.cache_data.clear()
        st.rerun()


if __name__ == "__main__":
    main()
