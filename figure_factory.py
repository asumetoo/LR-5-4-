from lab_python_oop.rectangle import Rectangle
from lab_python_oop.circle import Circle
from lab_python_oop.square import Square


class FigureFactory:
    @staticmethod
    def create_rectangle(color, width, height):
        return Rectangle(color, width, height)

    @staticmethod
    def create_circle(color, radius):
        return Circle(color, radius)

    @staticmethod
    def create_square(color, side):
        return Square(color, side)