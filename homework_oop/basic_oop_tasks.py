# 1) Створіть клас Book, який має такі властивості:
#    - назва книги
#    - автор книги
#    - кількість сторінок
#    Додайте методи:
#    - аксесори
#    - метод, який виводить інформацію про книгу
#    - метод, який повертає True, якщо кількість сторінок більше 300,
#      інакше False.
#    Книги нехай будуть автора Дэниел Киз.
class Book:
    def __init__(self, title, author, pages):
        self.__title = title
        self.__author = author
        self.__pages = pages

    def get_title(self):
        return self.__title

    def set_title(self, value):
        self.__title = value

    def get_author(self):
        return self.__author

    def set_author(self, value):
        self.__author = value

    def get_pages(self):
        return self.__pages

    def set_pages(self, value):
        self.__pages = value

    def show_info(self):
        return (
            f"Title: {self.__title}\n"
            f"Author: {self.__author}\n"
            f"Pages: {self.__pages}"
        )

    def has_more_than_300_pages(self):
        return self.__pages > 300


# 2) Створіть клас Counter, який є лічильником:
#    - count (початкове значення дорівнює 0).
#    Методи:
#    increment(): збільшує значення на 1,
#    decrement(): зменшує значення на 1,
#    reset(): скидає значення лічильника на 0,
#    get_value(): повертає поточне значення лічильника.
class Counter:
    def __init__(self):
        self.count = 0

    def increment(self):
        self.count += 1

    def decrement(self):
        self.count -= 1

    def reset(self):
        self.count = 0

    def get_value(self):
        return self.count


# 3) Створіть клас Calculator, який виконує прості арифметичні операції:
#    додавання, віднімання, множення та ділення.
#    Використовуйте статичні методи.
#    Методи:
#    add(a, b): повертає суму двох чисел,
#    subtract(a, b): повертає різницю двох чисел,
#    multiply(a, b): повертає добуток двох чисел,
#    divide(a, b): повертає результат ділення, якщо дільник не дорівнює нулю;
#    інакше виводить повідомлення "Ділення на нуль!".
class Calculator:
    @staticmethod
    def add(a, b):
        return a + b

    @staticmethod
    def subtract(a, b):
        return a - b

    @staticmethod
    def multiply(a, b):
        return a * b

    @staticmethod
    def divide(a, b):
        if b == 0:
            return "Ділення на нуль!"
        return a / b


# 4) Створіть клас Rectangle, який має два властивості: ширина та висота.
#    Методи:
#    area(): повертає площу прямокутника,
#    perimeter(): повертає периметр прямокутника,
#    is_square(): повертає True, якщо це квадрат
#    (ширина дорівнює висоті), інакше False.
class Rectangle:
    def __init__(self, width, height):
        self.width = width
        self.height = height

    def area(self):
        return self.width * self.height

    def perimeter(self):
        return 2 * (self.width + self.height)

    def is_square(self):
        return self.width == self.height


# 5) Створіть клас BankAccount, який має властивості:
#    - власник рахунку
#    - баланс
#    Методи:
#    deposit(amount): збільшує баланс на amount,
#    withdraw(amount): зменшує баланс на amount, якщо достатньо коштів,
#    інакше виводить повідомлення: "Недостатньо коштів на рахунку!",
#    display_balance(): виводить поточний баланс.
#    Власник може бути Тетяна.
class BankAccount:
    def __init__(self, owner, balance):
        self.owner = owner
        self.balance = balance

    def deposit(self, amount):
        self.balance += amount

    def withdraw(self, amount):
        if amount > self.balance:
            return "Недостатньо коштів на рахунку!"

        self.balance -= amount
        return f"Withdraw: {amount}"

    def display_balance(self):
        return f"Owner: {self.owner}, balance: {self.balance}"


def demo_basic_oop_tasks():
    print("Task 1:")
    book1 = Book("Flowers for Algernon", "Daniel Keyes", 311)
    book2 = Book("The Minds of Billy Milligan", "Daniel Keyes", 456)
    print(book1.show_info())
    print("More than 300 pages:", book1.has_more_than_300_pages())
    print()
    print(book2.show_info())
    print("More than 300 pages:", book2.has_more_than_300_pages())

    print("\nTask 2:")
    counter = Counter()
    counter.increment()
    counter.increment()
    counter.decrement()
    print("Counter value:", counter.get_value())
    counter.reset()
    print("Counter after reset:", counter.get_value())

    print("\nTask 3:")
    print("Add:", Calculator.add(10, 5))
    print("Subtract:", Calculator.subtract(10, 5))
    print("Multiply:", Calculator.multiply(10, 5))
    print("Divide:", Calculator.divide(10, 5))
    print("Divide by zero:", Calculator.divide(10, 0))

    print("\nTask 4:")
    rectangle = Rectangle(10, 5)
    square = Rectangle(7, 7)
    print("Rectangle area:", rectangle.area())
    print("Rectangle perimeter:", rectangle.perimeter())
    print("Rectangle is square:", rectangle.is_square())
    print("Square is square:", square.is_square())

    print("\nTask 5:")
    account = BankAccount("Tetiana", 5000)
    print(account.display_balance())
    account.deposit(1500)
    print("After deposit:", account.display_balance())
    print(account.withdraw(2000))
    print("After withdraw:", account.display_balance())
    print(account.withdraw(10000))
