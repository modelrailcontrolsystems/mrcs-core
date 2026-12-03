"""
Created on 27 Oct 2026

@author: Bruno Beloff (bbeloff@me.com)

python -m unittest -v unit/data/test_csv.py

https://realpython.com/python-testing/
https://www.jetbrains.com/help/pycharm/creating-tests.html
"""

import unittest

from mrcs_core.data.csv import CSV
from mrcs_core.test_support.mrcs_test_case import MRCSTestCase


# --------------------------------------------------------------------------------------------------------------------

class TestCSV(MRCSTestCase):
    __SCRATCH_FILENAME = 'test_csv_1.csv'


    @classmethod
    def tearDownClass(cls):
        cls.remove_scratch_file(cls.__SCRATCH_FILENAME)


    def setUp(self):
        self.remove_scratch_file(self.__SCRATCH_FILENAME)


    @classmethod
    def __sample_dict_initial_array_1(cls):
        return [
            {'a': 1, 'b': 'one', 'c': '', 'd': None, 'e': 1.1},
            {'a': 2, 'b': 'two', 'c': '', 'd': None, 'e': 2.2}
        ]


    @classmethod
    def __sample_dict_initial_array_2(cls):
        return [
            {'a': 3, 'b': 'three', 'c': '', 'd': None, 'e': 3.3},
            {'a': 4, 'b': 'four', 'c': '', 'd': None, 'e': 4.4}
        ]


    @classmethod
    def __sample_dict_final_array_1(cls):
        return [
            {'a': 1.0, 'b': 'one', 'c': '', 'd': None, 'e': 1.1},
            {'a': 2.0, 'b': 'two', 'c': '', 'd': None, 'e': 2.2}
        ]


    @classmethod
    def __sample_dict_final_array_2(cls):
        return [
            {'a': 1.0, 'b': 'one', 'c': '', 'd': None, 'e': 1.1},
            {'a': 2.0, 'b': 'two', 'c': '', 'd': None, 'e': 2.2},
            {'a': 3.0, 'b': 'three', 'c': '', 'd': None, 'e': 3.3},
            {'a': 4.0, 'b': 'four', 'c': '', 'd': None, 'e': 4.4}
        ]


    # ----------------------------------------------------------------------------------------------------------------

    def test_csv_write(self):
        data1 = self.__sample_dict_initial_array_1()
        abs_filename = self.scratch_path(self.__SCRATCH_FILENAME)
        CSV.write(data1, filename=abs_filename)
        data2 = CSV.read(filename=abs_filename)
        self.assertEqual(self.__sample_dict_final_array_1(), data2)


    def test_csv_write_empty(self):
        data1 = []
        abs_filename = self.scratch_path(self.__SCRATCH_FILENAME)
        CSV.write(data1, filename=abs_filename)
        data2 = CSV.read(filename=abs_filename)
        self.assertEqual([], data2)


    def test_csv_append(self):
        abs_filename = self.scratch_path(self.__SCRATCH_FILENAME)
        CSV.write(self.__sample_dict_initial_array_1(), filename=abs_filename)
        CSV.write(self.__sample_dict_initial_array_2(), filename=abs_filename, append=True)
        data2 = CSV.read(filename=abs_filename)
        self.assertEqual(self.__sample_dict_final_array_2(), data2)


# --------------------------------------------------------------------------------------------------------------------

if __name__ == "__main__":
    unittest.main()
