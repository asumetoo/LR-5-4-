import unittest
from lab_python_oop.figure_factory import FigureFactory


class TestFiguresTDD(unittest.TestCase):
    def setUp(self):
        self.factory = FigureFactory()

    def test_rectangle_creation(self):
        rect = self.factory.create_rectangle("синего", 5, 10)
        self.assertEqual(rect.area(), 50)
        self.assertEqual(rect.name, "Прямоугольник")

    def test_circle_creation(self):
        circle = self.factory.create_circle("зеленого", 7)
        self.assertAlmostEqual(circle.area(), 153.94, places=2)

    def test_square_creation(self):
        square = self.factory.create_square("красного", 4)
        self.assertEqual(square.area(), 16)


if __name__ == '__main__':
    unittest.main()