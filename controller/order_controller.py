# controller/order_controller.py
from model.menu import Menu
from view.user_view import UserView

class OrderController:
    def __init__(self):
        self.menu = Menu()
        self.view = UserView()
        self.order_list = []

    def take_order(self):
        menu_items = self.menu.get_menu()
        self.view.show_menu(menu_items)

        while True:
            choice = self.view.ask_choice()
            if choice == 0:  # exit condition
                break

            item = self.menu.get_item(choice)
            if item:
                quantity = self.view.ask_quantity()
                if quantity > 0:
                    subtotal = item['price'] * quantity
                    self.order_list.append({
                        "name": item['name'],
                        "quantity": quantity,
                        "subtotal": subtotal
                    })
                    print(f"✅ Added {quantity} x {item['name']} to order.")
                else:
                    print("⚠️ Quantity should be greater than 0.")
            else:
                print("❌ Item not found. Please try again.")

        # Calculate total
        total = sum(item['subtotal'] for item in self.order_list)
        self.view.show_order(self.order_list, total)
        self.view.thank_you()
