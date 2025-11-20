import unittest
from deck_of_card_game import card, deck
class card_test(unittest.Testcase):
	def setUp(self):
		self.card = card("Hearts", "A")
	def test_init(self):
		self.assertEqual(self.card.suit, "Hearts")
		self.assertEqual(self.card.value, "A")






if __name__ == "__main__":
	unittest.main()