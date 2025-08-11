from Amazon.Properties.Db_Connection import getConnection
import re

class Payment:
    def __init__(self, cart, username):
        self.cart = cart
        self.username = username
        self.connection = getConnection()
        self.cursor = self.connection.cursor()

    def checkOut(self):
        if not self.cart.cart_items:
            print("Your cart is empty. Cannot proceed to checkout.")
            return

        print("\nCheckout Summary:")
        total = 0
        for item in self.cart.cart_items:
            item_total = item['price'] * item['quantity']
            total += item_total
            print(f"Product ID: {item['product_id']} | Name: {item['name']} | Quantity: {item['quantity']} | Subtotal: Rs.{item_total:.2f}")
        print(f"\nTotal Amount: Rs.{total:.2f}")

        print("\nChoose Payment Method:")
        print("1. Cash on Delivery")
        print("2. UPI")

        choice = input("Enter your choice (1/2): ").strip()

        if choice == '1':
            self.cash_on_delivery()
        elif choice == '2':
            self.upiPayment()
        else:
            print("Invalid payment option. Try again.")

    def cashOnDelivery(self):
        address = input("\nEnter your delivery address: ").strip()
        if not address:
            print("Address cannot be empty.")
            return

        self.processOrder("Cash on Delivery", address)
        print(f"\nOrder will be delivered to:\n{address}")
        print("Order placed successfully with Cash on Delivery.")
        self.cart.cart_items.clear()

    def upiPayment(self):
        upi_id = input("\nEnter your UPI ID (example: name@bank): ").strip()
        if not self.validateUpi(upi_id):
            print("Invalid UPI ID format.")
            return

        print("Processing payment...")
        self.processOrder("UPI", upi_id)
        print("Payment successful via UPI.")
        print("Order placed successfully.")
        self.cart.cart_items.clear()

#Validating UPI
    def validateUpi(self, upi_id):
        pattern = r'^[\w.\-]+@[\w]+$'  
        return re.match(pattern, upi_id) is not None

    def processOrder(self, payment_method, address_or_upi):
        for item in self.cart.cart_items:
            product_id = item['product_id']
            quantity = item['quantity']

            
            self.cursor.callproc("insert_order", [product_id, quantity, self.username, payment_method, address_or_upi])

           
            self.cursor.callproc("update_stock", [product_id, quantity])

        self.connection.commit()  
