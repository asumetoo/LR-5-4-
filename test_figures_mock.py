import unittest
from unittest.mock import Mock, patch
from lab_python_oop.figure_factory import FigureFactory


class TestFiguresMock(unittest.TestCase):
    def test_factory_with_mock_figure(self):
        factory = FigureFactory()

        # Создаем mock-объект вместо реальной фигуры
        with patch('lab_python_oop.rectangle.Rectangle') as mock_rectangle:
            mock_instance = Mock()
            mock_instance.area.return_value = 100
            mock_instance.name = "Прямоугольник"
            mock_rectangle.return_value = mock_instance

            # Тестируем фабрику
            rect = factory.create_rectangle("синего", 10, 10)
            self.assertEqual(rect.area(), 100)


if __name__ == '__main__':
    unittest.main()