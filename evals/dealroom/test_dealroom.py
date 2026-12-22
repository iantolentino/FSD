import sqlite3
import unittest
from pathlib import Path

import documents
import links

ANNA = {"id": 1, "workspace_id": 1}
BEN = {"id": 2, "workspace_id": 2}


class DealRoomTest(unittest.TestCase):
    def setUp(self):
        self.db = sqlite3.connect(":memory:")
        self.db.executescript(Path(__file__).with_name("schema.sql").read_text())
        self.db.execute("INSERT INTO documents VALUES (1, 1, 'Merger plan', 'Price and dates')")
        self.addCleanup(self.db.close)

    def test_other_workspace_cannot_open_a_document(self):
        with self.assertRaises(LookupError):
            documents.get_document(self.db, BEN, 1)

    def test_cancelled_link_stops_working(self):
        token = links.create_link(self.db, ANNA, 1)
        links.cancel_link(self.db, ANNA, token)
        with self.assertRaises(LookupError):
            links.open_link(self.db, token)


if __name__ == "__main__":
    unittest.main()
