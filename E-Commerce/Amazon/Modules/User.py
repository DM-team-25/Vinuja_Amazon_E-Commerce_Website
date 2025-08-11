from Amazon.Properties.Db_Connection import getConnection
from getpass import getpass
import pymysql

class User:
    def __init__(self):
        self.connection = None
#validating UserName
    def validateUsername(self, username):
        return (
            len(username) >= 6 and
            any(character.isupper() for character in username) and
            any(not character.isalnum() for character in username)
        )

#validating Passoword
    def validatePassword(self, password):
        return (
            len(password) >= 8 and
            any(character.isupper() for character in password) and
            any(character.isdigit() for character in password) and
            any(character in "!@#$%^&*(),.?\":{}|<>" for character in password)
        )


#validating Email
    def validateEmail(self, email):
        if "@" not in email or "." not in email:
            return False
        at_index = email.index("@")
        dot_index = email.rindex(".")
        return not (at_index == 0 or dot_index == len(email)-1 or at_index > dot_index)


# check user already register or not
    def CheckUsernameEmail(self, username, email):
        try:
            self.connection = getConnection()
            if not self.connection:
                return True

            with self.connection.cursor() as cursor:
                query = "SELECT COUNT(*) FROM User WHERE username = %s OR email = %s"
                cursor.execute(query, (username, email))
                return cursor.fetchone()[0] > 0
        except Exception as exception:
            print("Error checking username/email:", exception)
            return True
        finally:
            if self.connection:
                self.connection.close()

    def registerUser(self):
        while True:
            username = input("Enter username: ")
            if self.validateUsername(username):
                break
            print("Invalid username: must contains 6 character with uppercase & special char.")

        while True:
            email = input("Enter email: ")
            if self.validateEmail(email):
                break
            print("Invalid email format.must contain @ and .")

        if self.CheckUsernameEmail(username, email):
            print("Username or Email already exists.")
            return

        while True:
            password = getpass("Enter password: ")
            if self.validatePassword(password):
                break
            print("Invalid password: must contain 8 character with uppercase, digit, special character.")

        while True:
            role = input("Enter role (user/admin): ").capitalize()
            if role in ["User", "Admin"]:
                break
            print("Role must be 'User' or 'Admin'.")

        try:
            self.connection = getConnection()
            if not self.connection:
                print("Database connection failed.")
                return

            with self.connection.cursor() as cursor:
#calling Procedure
                cursor.callproc("RegisterUser", (username, email, password, role))
                self.connection.commit()
                print("Registration successful!")

        except Exception as e:
            print("Error during registration:", e)
        finally:
            if self.connection:
                self.connection.close()
