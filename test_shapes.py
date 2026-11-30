import math
import unittest

import circle
import rectangle
import square
import triangle


class CircleTestCase(unittest.TestCase):
    def test_area_zero(self):
        self.assertEqual(circle.area(0), 0)

    def test_area_unit(self):
        self.assertAlmostEqual(circle.area(1), math.pi)

    def test_area_regular(self):
        self.assertAlmostEqual(circle.area(5), 25 * math.pi)

    def test_area_float(self):
        self.assertAlmostEqual(circle.area(1.5), 2.25 * math.pi)

    def test_perimeter_zero(self):
        self.assertEqual(circle.perimeter(0), 0)

    def test_perimeter_unit(self):
        self.assertAlmostEqual(circle.perimeter(1), 2 * math.pi)

    def test_perimeter_regular(self):
        self.assertAlmostEqual(circle.perimeter(5), 10 * math.pi)

    def test_area_negative_radius(self):
        # радиус не может быть отрицательным -> ожидаем ошибку
        with self.assertRaises(ValueError):
            circle.area(-1)

    def test_perimeter_negative_radius(self):
        with self.assertRaises(ValueError):
            circle.perimeter(-1)

    def test_area_wrong_type(self):
        with self.assertRaises(TypeError):
            circle.area("5")


class RectangleTestCase(unittest.TestCase):
    def test_area_zero(self):
        self.assertEqual(rectangle.area(10, 0), 0)

    def test_area_square_like(self):
        self.assertEqual(rectangle.area(10, 10), 100)

    def test_area_regular(self):
        self.assertEqual(rectangle.area(3, 4), 12)

    def test_area_float(self):
        self.assertAlmostEqual(rectangle.area(2.5, 4), 10)

    def test_perimeter_zero(self):
        self.assertEqual(rectangle.perimeter(0, 0), 0)

    def test_perimeter_regular(self):
        self.assertEqual(rectangle.perimeter(3, 4), 14)

    def test_perimeter_float(self):
        self.assertAlmostEqual(rectangle.perimeter(2.5, 1.5), 8)

    def test_area_negative_side(self):
        with self.assertRaises(ValueError):
            rectangle.area(-3, 4)

    def test_perimeter_negative_side(self):
        with self.assertRaises(ValueError):
            rectangle.perimeter(-3, 4)


class SquareTestCase(unittest.TestCase):
    def test_area_zero(self):
        self.assertEqual(square.area(0), 0)

    def test_area_regular(self):
        self.assertEqual(square.area(5), 25)

    def test_area_float(self):
        self.assertAlmostEqual(square.area(1.5), 2.25)

    def test_perimeter_zero(self):
        self.assertEqual(square.perimeter(0), 0)

    def test_perimeter_regular(self):
        self.assertEqual(square.perimeter(5), 20)

    def test_perimeter_float(self):
        self.assertAlmostEqual(square.perimeter(1.5), 6)

    def test_area_negative_side(self):
        with self.assertRaises(ValueError):
            square.area(-2)

    def test_perimeter_negative_side(self):
        with self.assertRaises(ValueError):
            square.perimeter(-2)


class TriangleTestCase(unittest.TestCase):
    def test_area_zero_height(self):
        self.assertEqual(triangle.area(10, 0), 0)

    def test_area_regular(self):
        self.assertEqual(triangle.area(6, 4), 12)

    def test_area_float(self):
        self.assertAlmostEqual(triangle.area(3, 2.5), 3.75)

    def test_perimeter_regular(self):
        self.assertEqual(triangle.perimeter(3, 4, 5), 12)

    def test_perimeter_equilateral(self):
        self.assertEqual(triangle.perimeter(2, 2, 2), 6)

    def test_perimeter_float(self):
        self.assertAlmostEqual(triangle.perimeter(1.5, 2.5, 3), 7)

    def test_area_negative_side(self):
        with self.assertRaises(ValueError):
            triangle.area(-6, 4)

    def test_perimeter_negative_side(self):
        with self.assertRaises(ValueError):
            triangle.perimeter(-3, 4, 5)

    def test_perimeter_impossible_triangle(self):
        # 1 + 2 < 10: такого треугольника не существует
        with self.assertRaises(ValueError):
            triangle.perimeter(1, 2, 10)


if __name__ == "__main__":
    unittest.main()
