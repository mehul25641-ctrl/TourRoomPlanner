import unittest
from decimal import Decimal
from tourroomplanner import Room, plan

class RoomTests(unittest.TestCase):
    def test_cheapest(self):
        r=plan(5,[Room("double",2,Decimal(100),3),Room("triple",3,Decimal(130),2)],2)
        self.assertEqual(r["rooms"],{"double":1,"triple":1})
        self.assertEqual(r["total_cost"],"460")
    def test_capacity(self):
        with self.assertRaises(ValueError): plan(7,[Room("double",2,Decimal(100),3)])
    def test_tie_prefers_no_empty_bed(self):
        r=plan(2,[Room("double",2,Decimal(100),1),Room("triple",3,Decimal(100),1)])
        self.assertEqual(r["unused_beds"],0)
    def test_invalid(self):
        with self.assertRaises(ValueError): plan(0,[Room("double",2,Decimal(100),3)])
