import csv
from io import StringIO
import unittest

from ledger import export


class Orders(unittest.TestCase):
    def test_customer_with_comma(self):
        output = StringIO()
        export([{"id": 1, "customer": "Lee, Jo"}], output)
        self.assertEqual(list(csv.reader(StringIO(output.getvalue()))),
                         [["id", "customer"], ["1", "Lee, Jo"]])
