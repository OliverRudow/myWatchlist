"""myWatchList — Entry point for running the watch list analysis."""

from mywatchlist import MyWatchListContainer


def main() -> None:
    """Run the watch list scan and evaluation."""
    with MyWatchListContainer() as watch_list:
        watch_list.run_watchlist()


if __name__ == "__main__":
    main()
