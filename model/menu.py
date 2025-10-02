# model/menu.py

class Menu:
    def __init__(self):
        # Dictionary of food items with prices
        self.food_items = {
            1: {"name": "Burger", "price": 150},
            2: {"name": "Pizza", "price": 300},
            3: {"name": "Fries", "price": 100},
            4: {"name": "Biryani", "price": 250},
            5: {"name": "Cold Drink", "price": 80},
        }

    def get_menu(self):
        """Return all menu items"""
        return self.food_items

    def get_item(self, item_id):
        """Return details of a single item"""
        return self.food_items.get(item_id, None)
