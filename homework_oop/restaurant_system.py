# 7) Створіть класи страва, замовлення та ресторан.
#    Зробіть меню через яке можна робити замовлення, та оновлювати меню.
#    Клас Dish:
#    назва
#    ціна
#    категорія
#
#    Методи:
#    повертати опис страви
#
#    Клас Order:
#    список страв
#
#    Методи:
#    додати страву в замовлення
#    видалити страву з замовлення
#    повернути загальну суму замовлення
#
#    Клас Restaurant:
#    список доступних страв
#
#    Методи:
#    додати страву в меню
#    вивести список доступних страв
#    Страви взяті з меню FREEDOM.
class Dish:
    def __init__(self, name, price, category):
        self.name = name
        self.price = price
        self.category = category

    def get_description(self):
        return f"{self.name} - {self.category} - {self.price} грн"


class Order:
    def __init__(self):
        self.dishes = []

    def add_dish(self, dish):
        self.dishes.append(dish)

    def remove_dish(self, dish_name):
        for dish in self.dishes:
            if dish.name.lower() == dish_name.lower():
                self.dishes.remove(dish)
                return f"Dish '{dish_name}' was removed from order."
        return f"Dish '{dish_name}' was not found in order."

    def get_total_amount(self):
        total = 0
        for dish in self.dishes:
            total += dish.price
        return total

    def show_order(self):
        if len(self.dishes) == 0:
            return "Order is empty."

        result = "Current order:\n"
        for dish in self.dishes:
            result += dish.get_description() + "\n"
        result += f"Total: {self.get_total_amount()} грн"
        return result


class Restaurant:
    def __init__(self):
        self.menu = []

    def add_dish_to_menu(self, dish):
        self.menu.append(dish)

    def show_available_dishes(self):
        if len(self.menu) == 0:
            return "Menu is empty."

        result = "Restaurant menu:\n"
        for dish in self.menu:
            result += dish.get_description() + "\n"
        return result.strip()


def show_restaurant_actions():
    print("Restaurant actions menu:")
    print("1) Show dishes")
    print("2) Add dish to order")
    print("3) Remove dish from order")
    print("4) Show total order amount")
    print("5) Update menu")


def demo_restaurant_system():
    print("Task 7:")
    restaurant = Restaurant()
    order = Order()

    spartak = Dish('Торт "Спартак"', 200, "Десерти")
    sweet_potato = Dish("Батат фрі", 255, "Гарніри")
    sausages = Dish("Ковбаски", 395, "М'ясні страви")
    salad = Dish("Салат з прошуто та персиком", 295, "Холодні закуски")

    restaurant.add_dish_to_menu(spartak)
    restaurant.add_dish_to_menu(sweet_potato)
    restaurant.add_dish_to_menu(sausages)
    restaurant.add_dish_to_menu(salad)

    show_restaurant_actions()
    print()
    print(restaurant.show_available_dishes())

    order.add_dish(sweet_potato)
    order.add_dish(sausages)
    print("\nAfter adding dishes to order:")
    print(order.show_order())

    print("\nRemove dish from order:")
    print(order.remove_dish("Батат фрі"))
    print(order.show_order())

    print("\nUpdate menu:")
    croutons = Dish("Грінки від Зінки", 185, "Закуски")
    restaurant.add_dish_to_menu(croutons)
    print(restaurant.show_available_dishes())
