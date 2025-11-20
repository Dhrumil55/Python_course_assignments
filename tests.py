import unittest
from activities import eat,nap, is_funny, laugh

class activitytest(unittest.TestCase):
	def test_eat_healthy(self):
		self.assertEqual(eat("brocoli",is_healthy=True),"i am eating brocoli, because my body is a temple")
	def test_eat_unhealthy(self):
		self.assertEqual(eat("pizza",is_healthy=False),"i am eating pizza, because yolo")
	def test_eat_unhealthy_boolean(self):
		with self.assertRaises(ValueError):
			eat("pizza", is_healthy="who cares")
	def test_nap_short(self):
		self.assertEqual(nap(1),"i feel refreshed")
	def test_nap_long(self):
		self.assertEqual(nap(3),"i slept for 3 hours ughh")
	def test_is_funny(self):
		self.assertEqual(is_funny('tim'), False)
	def test_is_funny_anyonewlse(self):
		self.assertTrue(is_funny('blue'),"blue should be funny")
		self.assertTrue(is_funny('black'),"black should be funny")
		self.assertTrue(is_funny('white'),"white should be funny")
	def test_laugh(self):
		self.assertIn(laugh(),("hi","heheh","ohoho"))


if __name__ == "__main__":
	unittest.main()