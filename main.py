# main.py
from controller.order_controller import OrderController

def main():
    print("=== 🥡 Welcome to Food Ordering System ===")
    controller = OrderController()
    controller.take_order()

if __name__ == "__main__":
    main()
