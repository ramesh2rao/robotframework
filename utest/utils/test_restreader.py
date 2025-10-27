import unittest
from io import StringIO

from robot.utils.restreader import read_rest_data


class TestRestReader(unittest.TestCase):

    def _read(self, rst_data):
        stream = StringIO(rst_data)
        stream.name = '<test file>'
        return read_rest_data(stream)

    def test_read_rest_data_single_block(self):
        rst_data = """
.. code:: robotframework

    *** Test Cases ***
    My Test
        Log    Hello, world!
"""
        result = self._read(rst_data)
        self.assertEqual(result, "*** Test Cases ***\nMy Test\n    Log    Hello, world!")

    def test_read_rest_data_multiple_blocks(self):
        rst_data = """
.. code:: robotframework

    *** Settings ***
    Library    OperatingSystem

.. code:: robotframework

    *** Test Cases ***
    My Test
        Log    Hello, world!
"""
        result = self._read(rst_data)
        expected = ("*** Settings ***\nLibrary    OperatingSystem\n"
                    "*** Test Cases ***\nMy Test\n    Log    Hello, world!")
        self.assertEqual(result, expected)

    def test_read_rest_data_no_robot_blocks(self):
        rst_data = """
.. code:: python

    def my_function():
        print("Hello, world!")
"""
        result = self._read(rst_data)
        self.assertEqual(result, "")

    def test_read_rest_data_empty_block(self):
        rst_data = '''
.. code:: robotframework
'''
        result = self._read(rst_data)
        self.assertEqual(result, "")

    def test_read_rest_data_no_code_blocks(self):
        rst_data = "Just some text."
        result = self._read(rst_data)
        self.assertEqual(result, "")


if __name__ == '__main__':
    unittest.main()
