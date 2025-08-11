from Amazon.Properties.Db_Connection import getConnection

class Product:
    def __init__(self, user_role, cart):
        self.connection = getConnection()
        self.cursor = self.connection.cursor()
        self.user_role = user_role
        self.cart = cart
#view Product - access both user and Admin
#user - view products and 
    def viewProducts(self):
        self.cursor.callproc('view_products')
        result = self.cursor.fetchall()

        if not result:
            print("No products available.")
            return

        print("\nAvailable Products:")
        for row in result:
            product_id, name, category, price, stock = row
            print(f"Product ID: {product_id} | Name: {name} | Category: {category} | Price: Rs.{price} | Stock: {stock}")
        if self.user_role.lower() != 'admin':
         add_to_cart = input("\nEnter the Product ID you want to add to cart (or 'no' to skip): ").strip()

         if add_to_cart.lower() != 'no':
            try:
                selected_id = int(add_to_cart)
                selected = self.getProductById(selected_id)

                if selected:
                    quantity = int(input("Enter quantity: "))
                    if quantity > 0 and quantity <= selected['stock']:
                        self.cart.addToCart(selected, quantity)
                    else:
                        print(" Invalid quantity. No Stock")
                else:
                    print(" Invalid Product ID.")
            except ValueError:
                print("Please enter a valid number.")

    def searchProduct(self, keyword):
        self.cursor.callproc('search_products', [keyword])
        result = self.cursor.fetchall()

        if not result:
            print("No products found. Please try a valid keyword.")
            return
   
        for row in result:
            product_id, name, category, price, stock = row
            print(f"\nProduct ID: {product_id} | Name: {name} | Category: {category} | Price: ₹{price} | Stock: {stock}")
            print("Compare on:")
            print(f"Flipkart: https://www.flipkart.com/search?q={name.replace(' ', '+')}")
            print(f"Meesho: https://www.meesho.com/search?q={name.replace(' ', '+')}")
         
            if self.user_role.lower() != 'admin':
             add = input("Do you want to add this product to cart? (yes/no): ").lower()
             if add == 'yes':
                try:
                    quantity = int(input("Enter quantity: "))
                    if quantity > 0 and quantity <= stock:
                        product_data = {
                            'product_id': product_id,
                            'name': name,
                            'category': category,
                            'price': price,
                            'stock': stock
                        }
                        self.cart.addToCart(product_data, quantity)
                    else:
                        print("Invalid quantity.")
                except ValueError:
                    print("Please enter a valid number for quantity.")
                continueShopping = input("Do you want to add another product to cart? (yes/no): ").lower()
                if continueShopping  != 'yes':
                   break

    def addProduct(self, name, category, price, stock):
        if self.user_role.lower() != 'admin':
            print("Access Denied: Only admin can add products.")
            return
        self.cursor.callproc('add_product', [name, category, price, stock])
        self.connection.commit()
        print("Product added successfully.")

    def deleteProduct(self, product_id):
        if self.user_role.lower() != 'admin':
            print("Access Denied: Only admin can delete products.")
            return
        self.cursor.callproc('delete_product', [product_id])
        self.connection.commit()
        print("Product deleted successfully.")

    def getProductById(self, product_id):
        self.cursor.callproc('get_product_by_id', [product_id])
        result = self.cursor.fetchall()

        if not result:
            return None

        row = result[0]
        return {
            'product_id': row[0],
            'name': row[1],
            'category': row[2],
            'price': row[3],
            'stock': row[4]
        }

    def close(self):
        self.cursor.close()
        self.connection.close()
