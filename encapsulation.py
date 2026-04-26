# Create a class Product
# Create private variable for price
# Add method set_price(price)
# Accept only values greater than 0
# Add method apply_discount(percent)
# Discount should not exceed 50%
# Update price after discount
# Add method get_price()
# Return current price





class Product:
    def __init__(self):
        self.__price = 0

    def set_price(self, price):
        if price > 0:
            self.__price = price
        else:
            print("Price must be greater than 0")

    def apply_discount(self, percent):
        if percent > 50:
            print("Discount cannot exceed 50%")
        elif percent < 0:
            print("Discount cannot be negative")
        else:
            discount_amount = (self.__price * percent) / 100
            self.__price -= discount_amount

    def get_price(self):
        return self.__price



p = Product()
p.set_price(1000)
p.apply_discount(20)
print(p.get_price())  


# Create a class Mobile
# Create private variable for password
# Add method set_password(pwd)
# Password must be at least 4 characters
# Add method unlock(pwd)
# Check password and print result
# Add method change_password(old_pwd, new_pwd)
# Change only if old password is correct
# New password must follow rules




class Mobile:
    def __init__(self):
        self.__password = None  # private variable

    def set_password(self, pwd):
        if len(pwd) >= 4:
            self.__password = pwd
            print("Password set successfully.")
        else:
            print("Password must be at least 4 characters.")

    def unlock(self, pwd):
        if self.__password is None:
            print("No password set.")
        elif pwd == self.__password:
            print("Mobile unlocked.")
        else:
            print("Incorrect password.")

    def change_password(self, old_pwd, new_pwd):
        if self.__password is None:
            print("No password set.")
        elif old_pwd != self.__password:
            print("Old password is incorrect.")
        elif len(new_pwd) < 4:
            print("New password must be at least 4 characters.")
        else:
            self.__password = new_pwd
            print("Password changed successfully.")


# Example usage
m = Mobile()
m.set_password("1234")
m.unlock("1234")
m.change_password("1234", "abcd")
m.unlock("abcd")


# Create a class Employee
# Create private variables:
# __salary
# __designation
# Add method set_salary(salary)
# Salary should be greater than 0
# Prevent invalid updates
# Add method get_salary()
# Return salary
# Add method set_designation(role)
# Allow only specific roles (e.g., "Manager", "Developer", "HR")
# Add method get_designation()
# Return designation
# Add method increment_salary(percent)
# Increase salary based on percentage
# Percentage should not exceed 30%
# Do not allow direct access to salary or designation from outside the class




class Employee:
    def __init__(self):
        self.__salary = 0
        self.__designation = None

    def set_salary(self, salary):
        if salary > 0:
            self.__salary = salary
            print("Salary updated successfully.")
        else:
            print("Invalid salary. Must be greater than 0.")

    def get_salary(self):
        return self.__salary

    def set_designation(self, role):
        allowed_roles = ["Manager", "Developer", "HR"]
        if role in allowed_roles:
            self.__designation = role
            print("Designation updated successfully.")
        else:
            print("Invalid designation. Allowed roles:", allowed_roles)

    def get_designation(self):
        return self.__designation

    def increment_salary(self, percent):
        if percent > 30:
            print("Increment percentage cannot exceed 30%.")
        elif percent <= 0:
            print("Increment percentage must be positive.")
        else:
            increment = self.__salary * (percent / 100)
            self.__salary += increment
            print(f"Salary increased by {percent}%. New salary: {self.__salary}")


# Example usage
emp = Employee()
emp.set_salary(50000)
print("Salary:", emp.get_salary())

emp.set_designation("Developer")
print("Designation:", emp.get_designation())

emp.increment_salary(20)
