class Cart:
    def __init__(self):
        self.cart_items = []

    def addToCart(self, product, quantity):  
        product['quantity'] = quantity
        self.cart_items.append(product)
        print(f"\n'{product['name']}' ({quantity}) added to cart.\n")

    def viewCart(self):
        if not self.cart_items:
            print("Your cart is empty.")
            return

        print("\nCart Items:")
        for item in self.cart_items:
            print(f"Product ID: {item['product_id']} | Name: {item['name']} | Price: Rs.{item['price']:.2f} | Quantity: {item['quantity']}")
