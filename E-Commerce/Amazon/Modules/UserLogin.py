from Amazon.Properties.Db_Connection import getConnection
from getpass import getpass
import pymysql


class UserLogin:
    def __init__(self):
        self.connection = None

    def loginUser(self):
        print("User Login")

        while True:
            username = input("Enter username: ")
            password = getpass("Enter password: ")
#DB connection call
            self.connection = getConnection()
            if not self.connection:
                print("Database connection failed.")
                return None, None

            try:
                with self.connection.cursor() as cursor:
                    cursor.callproc("LoginUser", (username, password))
                    result = cursor.fetchone()

                    if result:
                        role = result[1] if len(result) > 1 else "User"
                        print(f"Welcome, {result[0]} ({role})!")
                        return role, result[0]  #(role, username)
                    else:
                        print("Invalid credentials.")

            except Exception as e:
                print("Error during login:", e)
                return None, None

            finally:
                if self.connection:
                    self.connection.close()
