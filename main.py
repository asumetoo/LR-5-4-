from lab_python_oop.figure_factory import FigureFactory
from termcolor import colored


def main():
    print("=== Фабричный метод для создания фигур ===")

    # Создаем фигуры через фабрику
    factory = FigureFactory()

    r = factory.create_rectangle("синего", 22, 22)
    c = factory.create_circle("зеленого", 22)
    s = factory.create_square("красного", 22)

    print(r)
    print(c)
    print(s)

    print(colored("Это строка из внешнего пакета termcolor!", "red"))


if __name__ == "__main__":
    main()