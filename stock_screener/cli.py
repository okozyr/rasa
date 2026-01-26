"""Command-line interface for Stock Screener."""

import click
from rich.console import Console
from rich.table import Table
from rich.panel import Panel
from rich import box

from .screener import StockScreener
from .quicklists import QuickLists


console = Console()


def create_stock_table(df, title: str = "Stock Screener Results"):
    """Create a rich table from DataFrame."""
    table = Table(title=title, box=box.ROUNDED, show_header=True, header_style="bold cyan")

    if df.empty:
        console.print("[yellow]No results found[/yellow]")
        return None

    # Add columns
    for col in df.columns:
        table.add_column(str(col))

    # Add rows
    for _, row in df.iterrows():
        row_data = []
        for col in df.columns:
            value = row[col]
            # Format based on column type
            if col in ["change%", "change"]:
                if isinstance(value, (int, float)):
                    if value > 0:
                        row_data.append(f"[green]+{value:.2f}%[/green]" if col == "change%" else f"[green]+{value:.2f}[/green]")
                    elif value < 0:
                        row_data.append(f"[red]{value:.2f}%[/red]" if col == "change%" else f"[red]{value:.2f}[/red]")
                    else:
                        row_data.append(f"{value:.2f}")
                else:
                    row_data.append(str(value))
            elif col == "price":
                row_data.append(f"${value:,.2f}" if isinstance(value, (int, float)) else str(value))
            elif col == "volume":
                if isinstance(value, (int, float)):
                    if value >= 1_000_000:
                        row_data.append(f"{value/1_000_000:.1f}M")
                    elif value >= 1_000:
                        row_data.append(f"{value/1_000:.1f}K")
                    else:
                        row_data.append(str(int(value)))
                else:
                    row_data.append(str(value))
            elif col == "mktCap":
                if isinstance(value, (int, float)):
                    if value >= 1_000_000_000_000:
                        row_data.append(f"${value/1_000_000_000_000:.1f}T")
                    elif value >= 1_000_000_000:
                        row_data.append(f"${value/1_000_000_000:.1f}B")
                    elif value >= 1_000_000:
                        row_data.append(f"${value/1_000_000:.1f}M")
                    else:
                        row_data.append(f"${value:,.0f}")
                else:
                    row_data.append(str(value))
            else:
                row_data.append(str(value) if value is not None else "N/A")
        table.add_row(*row_data)

    return table


@click.group()
@click.version_option(version="1.0.0")
def cli():
    """Stock Screener CLI - Quick views of global stock markets."""
    pass


@cli.command()
@click.argument("market", type=click.Choice(["us", "uk", "germany", "france", "hong_kong", "india", "australia", "canada", "brazil", "singapore"]))
@click.option("--category", "-c", type=click.Choice(["gainers", "losers", "most_active"]), default="gainers", help="Category of stocks")
@click.option("--count", "-n", default=15, help="Number of stocks to display")
def market(market, category, count):
    """View stocks for a specific market.

    Example: stock-screener market us -c gainers -n 10
    """
    screener = StockScreener()

    title = f"{market.upper()} Market - {category.replace('_', ' ').title()}"
    console.print(Panel(f"[bold blue]Fetching {title}...[/bold blue]"))

    try:
        df = screener.get_market(market, category, count)
        table = create_stock_table(df, title)
        if table:
            console.print(table)
    except Exception as e:
        console.print(f"[red]Error: {e}[/red]")


@cli.command()
@click.option("--count", "-n", default=15, help="Number of stocks to display")
def us_gainers(count):
    """View top US stock gainers."""
    screener = StockScreener()
    console.print(Panel("[bold blue]Fetching US Top Gainers...[/bold blue]"))
    df = screener.get_us_gainers(count)
    table = create_stock_table(df, "US Top Gainers")
    if table:
        console.print(table)


@cli.command()
@click.option("--count", "-n", default=15, help="Number of stocks to display")
def us_losers(count):
    """View top US stock losers."""
    screener = StockScreener()
    console.print(Panel("[bold blue]Fetching US Top Losers...[/bold blue]"))
    df = screener.get_us_losers(count)
    table = create_stock_table(df, "US Top Losers")
    if table:
        console.print(table)


@cli.command()
@click.option("--count", "-n", default=15, help="Number of stocks to display")
def us_active(count):
    """View most active US stocks."""
    screener = StockScreener()
    console.print(Panel("[bold blue]Fetching US Most Active...[/bold blue]"))
    df = screener.get_us_most_active(count)
    table = create_stock_table(df, "US Most Active Stocks")
    if table:
        console.print(table)


@cli.command()
@click.option("--count", "-n", default=15, help="Number of stocks to display")
def uk_gainers(count):
    """View top UK stock gainers."""
    screener = StockScreener()
    console.print(Panel("[bold blue]Fetching UK Top Gainers...[/bold blue]"))
    df = screener.get_uk_gainers(count)
    table = create_stock_table(df, "UK Top Gainers")
    if table:
        console.print(table)


@cli.command()
@click.option("--count", "-n", default=15, help="Number of stocks to display")
def uk_active(count):
    """View most active UK stocks."""
    screener = StockScreener()
    console.print(Panel("[bold blue]Fetching UK Most Active...[/bold blue]"))
    df = screener.get_uk_most_active(count)
    table = create_stock_table(df, "UK Most Active Stocks")
    if table:
        console.print(table)


@cli.command()
@click.argument("sector", type=click.Choice(["technology", "healthcare", "financial", "energy", "consumer", "industrials", "utilities", "real_estate"]))
@click.option("--count", "-n", default=15, help="Number of stocks to display")
def sector(sector, count):
    """View stocks by sector.

    Example: stock-screener sector technology -n 10
    """
    screener = StockScreener()
    console.print(Panel(f"[bold blue]Fetching {sector.title()} Sector...[/bold blue]"))
    df = screener.get_sector(sector, count)
    table = create_stock_table(df, f"{sector.title()} Sector")
    if table:
        console.print(table)


@cli.command()
@click.option("--count", "-n", default=15, help="Number of results to display")
def crypto(count):
    """View cryptocurrency data."""
    screener = StockScreener()
    console.print(Panel("[bold blue]Fetching Cryptocurrency Data...[/bold blue]"))
    df = screener.get_crypto(count)
    table = create_stock_table(df, "Cryptocurrencies")
    if table:
        console.print(table)


@cli.command()
@click.argument("screener_id")
@click.option("--count", "-n", default=25, help="Number of results to display")
def screen(screener_id, count):
    """Run a custom screener by ID.

    Example: stock-screener screen most_actives -n 20
    """
    screener = StockScreener()
    console.print(Panel(f"[bold blue]Running screener: {screener_id}...[/bold blue]"))
    try:
        df = screener.screen_summary(screener_id, count)
        table = create_stock_table(df, f"Screener: {screener_id}")
        if table:
            console.print(table)
    except Exception as e:
        console.print(f"[red]Error: {e}[/red]")


@cli.command()
@click.option("--market", "-m", help="Filter by market (us, uk, europe, asia, americas)")
def quicklists(market):
    """List available quicklists/screeners."""
    ql = QuickLists()

    if market:
        try:
            lists = ql.get_market_quicklists(market)
            console.print(Panel(f"[bold blue]Quicklists for {market.upper()} Market[/bold blue]"))
            for key, desc in lists.items():
                console.print(f"  [cyan]{key}[/cyan]: {desc}")
        except ValueError as e:
            console.print(f"[red]{e}[/red]")
    else:
        all_lists = ql.get_all_quicklists()
        for category, lists in all_lists.items():
            console.print(Panel(f"[bold magenta]{category.upper()}[/bold magenta]"))
            for key, desc in lists.items():
                console.print(f"  [cyan]{key}[/cyan]: {desc}")
            console.print()


@cli.command()
@click.argument("markets", nargs=-1, required=True)
@click.option("--category", "-c", type=click.Choice(["gainers", "losers", "most_active"]), default="gainers")
@click.option("--count", "-n", default=5, help="Number of stocks per market")
def compare(markets, category, count):
    """Compare multiple markets side by side.

    Example: stock-screener compare us uk germany -c gainers -n 5
    """
    screener = StockScreener()
    console.print(Panel(f"[bold blue]Comparing markets: {', '.join(markets)}...[/bold blue]"))

    results = screener.compare_markets(list(markets), category, count)

    for market_name, df in results.items():
        table = create_stock_table(df, f"{market_name.upper()} - {category.title()}")
        if table:
            console.print(table)
            console.print()


def main():
    """Entry point for the CLI."""
    cli()


if __name__ == "__main__":
    main()
