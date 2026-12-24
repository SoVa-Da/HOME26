#1. Создайте класс Book с атрибутами title, author и year. Добавьте метод get_age(), который возвращает количество лет с момента публикации книги. Создайте несколько экземпляров класса и выведите информацию о них.
class Book:
    def __init__(self, title, author, year):
        self.title = title
        self.author = author
        self.year = year

    def get_age(self):
        current_year = 2026  # Текущий год
        return current_year - self.year

book1 = Book("1984", "Джордж Оруэлл", 1949)
book2 = Book("Война и мир", "Лев Толстой", 1869)

print(f"Книга: {book1.title}, Автор: {book1.author}, Год: {book1.year}, Возраст: {book1.get_age()} лет")
print(f"Книга: {book2.title}, Автор: {book2.author}, Год: {book2.year}, Возраст: {book2.get_age()} лет")

#2. Ресторан: создайте класс с именем Restaurant. Метод __***init***__() класса Restaurant должен содержать два атрибута: restaurant_name и cuisine_type. Создайте метод describe_ restaurant(), который выводит два атрибута, и метод open_restaurant(), который выводит сообщение о том, что ресторан открыт
class Restaurant:
    def __init__(self, restaurant_name, cuisine_type):
        self.restaurant_name = restaurant_name
        self.cuisine_type = cuisine_type

    def describe_restaurant(self):
        print(f'Ресторан: {self.restaurant_name}')
        print(f'Тип кухни: {self.cuisine_type}')

    def open_restaurant(self):
        print(f'Ресторан {self.restaurant_name} открыт!')

restaurant1 = Restaurant('Паста', 'итальянская')
restaurant2 = Restaurant('Чеджу', 'корейская')

restaurant1.describe_restaurant()
restaurant1.open_restaurant()

restaurant2.describe_restaurant()
restaurant2.open_restaurant()

#3. Создайте класс Shape с методом area(). Затем создайте классы Rectangle и Circle, которые наследуются от Shape и реализуют метод area() для расчета площади прямоугольника и круга соответственно. Создайте несколько объектов каждого класса и выведите их площади.
class Shape:
    def area(self):
        pass

class Rectangle(Shape):
    def __init__(self, width, height):
        self.width = width
        self.height = height

    def area(self):
        return self.width * self.height

class Circle(Shape):
    def __init__(self, radius):
        self.radius = radius

    def area(self):
        return 3.14 * self.radius ** 2

rect1 = Rectangle(7, 4)
rect2 = Rectangle(10, 3)

circle1 = Circle(5)
circle2 = Circle(2)

print(f'Площадь первого прямоугольника (7 на 4): {rect1.area()}')
print(f'Площадь второго прямоугольника (10 на 3): {rect2.area()}')
print(f'Площадь первого круга (радиус 5): {circle1.area()}')
print(f'Площадь второго круга (радиус 2): {circle2.area()}')