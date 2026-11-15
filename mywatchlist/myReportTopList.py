"""myReportTopList.py."""

__title__: str = "myReportTopList"
__version__: str = "0.1.0"
__author__: str = "Oliver Rudow"
__email__: str = "oliver.rudow@googlemail.com"
__copyright__: str = "Copyright 2026, Brain Center Höfen"

import dataclasses
from typing import Optional
from mytuple import myTuple
from mydatabase import mySQLDataBase
from myfilebase import myFileBase
from mysharesdefinition import myReportTopListDefinitions
from mywatchlist import myTableSQLReportTopList


@dataclasses.dataclass(init=False)
class MyReportTopList(mySQLDataBase.MySQLDataBase):
    """Report-Generierung über SQL-Abfragen.

    Erstellt zusammengefasste Report-Tabellen mit den wichtigsten Informationen
    für den Export, basierend auf Ranking- und Performance-Daten.
    """
    # Tuple Definition
    _index_tuple: myTuple.MyTuple = dataclasses.field(repr=False, default_factory=myTuple.MyTuple)

    # FileBase
    _my_file: myFileBase.MyFileBase = dataclasses.field(repr=False, default_factory=myFileBase.MyFileBase)

    # SQL Table Static Watch List
    _my_table_sql_report_top_list: myTableSQLReportTopList.MyTableSQLReportTopList = (
        dataclasses.field(repr=False, default_factory=myTableSQLReportTopList.MyTableSQLReportTopList))

    # table data as list of dict from SQL Data Base


    def __init__(self, str_working_directory: Optional[str] = None,
                 str_data_base_filename: Optional[str] = None) -> None:
        super().__init__()

        # init myTuple
        self._index_tuple = myTuple.MyTuple

        # init FileBase w/o Config
        self._my_file = myFileBase.MyFileBase()

        # init working directory for Data Base
        if str_working_directory is not None:

            self._my_file.set_directory(str_working_directory)

        else:

            self._my_file.set_directory(myReportTopListDefinitions.STR_DATA_BASE_DIR_NAME)

        # init data base filename
        if str_data_base_filename is not None:

            self._my_file.set_file_name(str_data_base_filename)

        else:

            self._my_file.set_file_name(myReportTopListDefinitions.STR_DATA_BASE_FILE_NAME)

        self._list_column_names = []

        # SQL Data Base Name
        self.set_sql_data_base_name(self._my_file.get_entire_file_name)

        # SQL Data Base Connection Settings
        self.set_sql_connection_timeout(myReportTopListDefinitions.DATA_BASE_TIMEOUT)

        self.set_sql_connection_uri(myReportTopListDefinitions.DATA_BASE_CONNECTION_URI)

        # Open SQL DataBase
        self.open_sql_data_base()

        self._my_table_sql_report_top_list = myTableSQLReportTopList.MyTableSQLReportTopList(
            self._my_sql_connection,
            self._my_sql_cursor)

        self._list_column_names = self._my_table_sql_report_top_list.get_column_names()

        if len(self._list_column_names) == 0:

            self._list_column_names = myReportTopListDefinitions.LIST_REPORT_TOP_LIST_COLUMN_NAMES

        elif len(self._list_column_names) < len(
                myReportTopListDefinitions.LIST_REPORT_TOP_LIST_COLUMN_NAMES):

            self._list_column_names = myReportTopListDefinitions.LIST_REPORT_TOP_LIST_COLUMN_NAMES

        self._int_num_columns = len(self._list_column_names)

    def reset_report_top_list(self) -> None:

        self._my_table_sql_report_top_list.drop_sql_table()

        self._my_table_sql_report_top_list.create_sql_data_base_table()

    def get_entire_data_base_file_name(self) -> str:

        return self._my_file.get_entire_file_name

    def get_table_column_names(self) -> list:

        return self._list_column_names

    def create_overall_report_tables(self) -> None:

        self._my_table_sql_report_top_list.create_report_top_list()

    def get_overall_score_table(self) -> list:

        return self._my_table_sql_report_top_list.get_overall_score_report_data()

    def get_twenty_day_change_table(self) -> list:

        return self._my_table_sql_report_top_list.get_twenty_day_change_report_data()

    def get_combined_overall_score_twenty_day_change_table(self) -> list:

        return  self._my_table_sql_report_top_list.get_combined_overall_score_twenty_day_change_report_data()

    def get_combined_overall_score_twenty_day_change__array_table(self) -> list:

        return  self._my_table_sql_report_top_list.get_combined_overall_score_twenty_day_change_array()

    def get_report_top_list_today_largest_relative_change(self) ->list[tuple]:

        return self._my_table_sql_report_top_list.get_report_top_list_today_largest_relative_change()

    def get_report_top_list_today_largest_shift_combined_with_highest_score(self) -> list[tuple]:

        return self._my_table_sql_report_top_list.get_report_top_list_today_largest_shift_combined_with_highest_score()

    def get_isin_data_of_combined_overall_score_twenty_day_change_report_data(self, str_isin: str) -> dict:

        return self._my_table_sql_report_top_list.get_isin_data_of_combined_overall_score_twenty_day_change_report_data(str_isin)


if __name__ == "__main__":
    myReportTop = MyReportTopList('/Users/oliverrudow/PycharmProjects/Data', 'shares_data_base.db')
    # print(myReportTop.get_report_top_list_today_largest_relative_change())
    print(myReportTop.get_report_top_list_today_largest_shift_combined_with_highest_score())
