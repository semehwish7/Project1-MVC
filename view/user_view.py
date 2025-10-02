# view/user_view.py

class UserView:
    def show_menu(self, menu):
        print("\n🍽️ Available Menu:")
        for item_id, details in menu.items():
            print(f"{item_id}. {details['name']} - Rs.{details['price']}")

    def ask_choice(self):
        try:
            return int(input("\n👉 Enter item number to order (0 to finish): "))
        except ValueError:
            print("⚠️ Invalid input! Enter numbers only.")
            return -1

    def ask_quantity(self):
        try:
            return int(input("🔢 Enter quantity: "))
        except ValueError:
            print("⚠️ Invalid input! Enter numbers only.")
            return 0

    def show_order(self, order_list, total):
        print("\n🛒 Your Order Summary:")
        for item in order_list:
            print(f"{item['name']} x {item['quantity']} = Rs.{item['subtotal']}")
        print(f"💰 Total Bill: Rs.{total}")

    def thank_you(self):
        print("\n🙏 Thank you for ordering with us! Enjoy your meal.")
