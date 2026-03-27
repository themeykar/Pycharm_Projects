import unittest

def add(x, y):
  """Returns the sum of two numbers."""
  return x + y

class TestAdd(unittest.TestCase):

  def test_add_positive(self):
    result = add(5, 3)
    self.assertEqual(result, 8)

  def test_add_negative(self):
    result = add(-2, 7)
    self.assertEqual(result, 5)

if __name__ == "__main__":
  unittest.main()


def calculate_square(number):
    return number * 2

class TestCalculateSquare(unittest.TestCase):

    def test_square_number(self):
        result = calculate_square(5)
        self.assertEqual(result, 25)

if __name__ == "__main__":
    unittest.main()