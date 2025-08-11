"""
Title      :Amazon - E-commerce Website
Author     :M.Vinuja
Created At :05/08/2025
Updated At :08/08/2025
Reviewed by:Sabapathi Shanmugam
Reviewed At:07/08/2025
"""

from Amazon.Modules.User import User
from Amazon.Modules.UserLogin import UserLogin
from Amazon.Modules.Product import Product  
from Amazon.Modules.Cart import Cart  
from Amazon.Modules.Payment import Payment

def runApplication():
    while True:
        print(" Amazon App ")
        print("1. Register")
        print("2. Login")
        print("3. Exit")

        choice = input("Enter your choice: ")

        if choice == "1":
            User().registerUser()

        elif choice == "2":
            role, username = UserLogin().loginUser()

            if role is None or username is None:
                print("Login failed.")
                continue

           
            cart = Cart()  
            product = Product(role,cart)
            payment = Payment(cart, username)

            while True:
                print(f"\nProduct Menu ({role.upper()})")
                print("1. View Products")
                print("2. Search Product")
                if role.lower() == 'admin':
                    print("3. Add Product")
                    print("4. Delete Product")
                else:
                    print("3. View Cart")
                    print("4. Checkout")
                print("5. Logout")

                option = input("Enter your choice: ")

                if option == "1":
                    products = product.viewProducts()
                    if role.lower() != "admin":
                        add_choice = input("Do you want to add any product to cart? (yes/no): ").lower()
                        if add_choice == "yes":
                            product_id = int(input("Enter product ID to add to cart: "))
                            quantity = int(input("Enter quantity: "))
                            selected = product.getProductById(product_id)
                            if selected:
                                if selected['stock'] >= quantity:
                                    cart.addToCart(selected, quantity)
                                else:
                                    print("Not enough stock available.")
                            else:
                                print("Invalid product ID.")

                elif option == "2":
                    keyword = input("Enter keyword to search: ")
                    matched = product.searchProduct(keyword)
                    if role.lower() != "admin" and matched:
                        add_choice = input("Do you want to add any product to cart? (yes/no): ").lower()
                        if add_choice == "yes":
                            product_id = int(input("Enter product ID to add to cart: "))
                            quantity = int(input("Enter quantity: "))
                            selected = product.getProductById(product_id)
                            if selected:
                                if selected['stock'] >= quantity:
                                    cart.addToCart(selected, quantity)
                                else:
                                    print("Not enough stock available.")
                            else:
                                print("Invalid product ID.")

                elif option == "3":
                    if role.lower() == "admin":
                        name = input("Enter product name: ")
                        category = input("Enter product category: ")
                        price = float(input("Enter product price: "))
                        stock = int(input("Enter stock quantity: "))
                        product.addProduct(name, category, price, stock)
                    else:
                        cart.viewCart()

                elif option == "4":
                    if role.lower() == "admin":
                        product_id = int(input("Enter product ID to delete: "))
                        product.deleteProduct(product_id)
                    else:
                        payment.checkOut()
                elif choice == "5":
                    payment.checkout()
                elif option == "6":
                    product.close()
                    print("Logged out.")
                    break

                else:
                    print("Invalid option or permission denied.")

        elif choice == "3":
            print("Thank you!")
            break

        else:
            print("Invalid choice. Please try again.")

runApplication()


