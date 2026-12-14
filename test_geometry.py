import unittest
import math
import circle
import rectangle
import square
import triangle


class CircleTestCase(unittest.TestCase):
    def test_zero_radius(self):
        self.assertEqual(circle.area(0), 0)
        self.assertEqual(circle.perimeter(0), 0)

    def test_positive_radius(self):
        self.assertAlmostEqual(circle.area(5), math.pi * 25)
        self.assertAlmostEqual(circle.perimeter(5), 2 * math.pi * 5)


class RectangleTestCase(unittest.TestCase):
    def test_zero_side(self):
        self.assertEqual(rectangle.area(10, 0), 0)
        self.assertEqual(rectangle.perimeter(10, 0), 20)

    def test_normal_sides(self):
        self.assertEqual(rectangle.area(10, 5), 50)
        self.assertEqual(rectangle.perimeter(10, 5), 30)


class SquareTestCase(unittest.TestCase):
    def test_zero_side(self):
        self.assertEqual(square.area(0), 0)
        self.assertEqual(square.perimeter(0), 0)

    def test_positive_side(self):
        self.assertEqual(square.area(4), 16)
        self.assertEqual(square.perimeter(4), 16)


class TriangleTestCase(unittest.TestCase):
    def test_zero_values(self):
        self.assertEqual(triangle.area(10, 0), 0)
        self.assertEqual(triangle.perimeter(0, 0, 0), 0)

    def test_normal_values(self):
        self.assertEqual(triangle.area(10, 5), 25)
        self.assertEqual(triangle.perimeter(3, 4, 5), 12)


if __name__ == '__main__':
    unittest.main()
