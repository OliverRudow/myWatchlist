"""Basic import and API tests for myWatchList package."""

import unittest


class TestPackageImports(unittest.TestCase):
    """Verify that the package exports are accessible."""

    def test_import_container(self) -> None:
        from mywatchlist import MyWatchListContainer
        self.assertIsNotNone(MyWatchListContainer)

    def test_import_ranking(self) -> None:
        from mywatchlist import MyRankingWatchList
        self.assertIsNotNone(MyRankingWatchList)

    def test_import_report(self) -> None:
        from mywatchlist import MyReportTopList
        self.assertIsNotNone(MyReportTopList)

    def test_import_sql_ranking_table(self) -> None:
        from mywatchlist import MyTableSQLRankingWatchList
        self.assertIsNotNone(MyTableSQLRankingWatchList)

    def test_import_sql_report_table(self) -> None:
        from mywatchlist import MyTableSQLReportTopList
        self.assertIsNotNone(MyTableSQLReportTopList)

    def test_all_exports(self) -> None:
        import mywatchlist
        expected = {
            "MyWatchListContainer",
            "MyRankingWatchList",
            "MyReportTopList",
            "MyTableSQLRankingWatchList",
            "MyTableSQLReportTopList",
        }
        self.assertEqual(set(mywatchlist.__all__), expected)


if __name__ == "__main__":
    unittest.main()
