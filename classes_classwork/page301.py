# 9-6. 
class Restaurant:
  """This class handles restaurant related operations"""

  def __init__(self, restaurant_name, cuisine_type) -> None:
    """Initialize the restaurant."""
    self.restaurant_name = restaurant_name
    self.cuisine_type = cuisine_type

  def describe_restaurant(self):
    """Describe the restaurant."""
    print(f"\nThe restaurant is called {self.restaurant_name}")
    print(f"It serves {self.cuisine_type}")

  def open_restaurant(self):
    """Open the restaurant."""
    print(f"The restaurant is open")

class IceCreamStand(Restaurant):
  """Represent an ice cream stand."""
  def __init__(self, restaurant_name, cuisine_type):
    """Initialize the ice cream stand."""
    super().__init__(restaurant_name, cuisine_type)
    self.flavors = ["chocolate", "vanilla", "strawberry", "mint"]

  def display_flavors(self):
    """Display the flavors of ice cream."""
    for flavor in self.flavors:
      print("\n \nHere are some flavours of ice cream we have:")
      print(f"{flavor} ice-cream")

print("\n===============================")
ice_cream_stand = IceCreamStand("Genesis Ice Cream", "Ice Cream")
ice_cream_stand.describe_restaurant()
ice_cream_stand.display_flavors()


# 9-7. Admin: 

class User:
  """Represent a user."""
  def __init__(self, first_name, last_name, age, gender, email, phone_number):
    self.first_name = first_name
    self.last_name = last_name
    self.age = age
    self.gender = gender
    self.email = email
    self.phone_number = phone_number

  def describe_user(self):
    """Describe the user."""
    print(f"Name: {self.first_name} {self.last_name}")
    print(f"Age: {self.age}")
    print(f"Gender: {self.gender}")
    print(f"Email: {self.email}")
    print(f"Phone Number: {self.phone_number}")

class Admin(User):
  def __init__(self, first_name, last_name, age, gender, email, phone_number):
    """Initialize the administrator."""
    super().__init__(first_name, last_name, age, gender, email, phone_number)
    self.privileges = ["can add post", "can delete post", "can ban user"]
    
  def show_privileges(self):
      """Show the administrator privileges."""
      print(f"Privileges: {self.privileges}")

print("\n===============================")    
admin = Admin("John", "Doe", 30, "Male", "johndoe@gmail.com", "123456789")
admin.describe_user()
admin.show_privileges()



# 9-8. Privileges: 
class Privileges:
  def __init__(self, privileges=["can add post", "can delete post", "can ban user"]):
    self.privileges = privileges

  def show_privileges(self):
        print(f"Privileges: {self.privileges}")

class Admin(User):
  def __init__(self, first_name, last_name, age, gender, email, phone_number):
    super().__init__(first_name, last_name, age, gender, email, phone_number)
    self.privileges = Privileges()

print("\n===============================")
admin = Admin("John", "Doe", 30, "Male", "johndoe@gmail.com", "123456789")
admin.describe_user()
admin.privileges.show_privileges()


# 9-9. Battery Upgrade: Use the final version of electric_car.py from this
print("\n===============================")
class Battery:
  """Represent a battery"""
  def __init__(self, battery_size=75):
    """Initialize the battery size"""
    self.battery_size = battery_size

  def describe_battery(self):
    """Describe the battery"""
    print(f"The battery is {self.battery_size}-kWh")

  def get_range(self):
    """Get the range of the battery"""
    if self.battery_size == 75:
      range_value = 260
    elif self.battery_size == 100:
      range_value = 315
    else:
      range_value = 200

    print(f"This car can go about {range_value} miles")

  def upgrade_battery(self):
    """Upgrade the battery to 65 if it isn't alrerady 65"""
    if self.battery_size != 65:
      self.battery_size = 65


class ElectricCar:
  """Represent an electric car"""
  def __init__(self, make, model, year):
    """Initialize the car"""
    self.make = make
    self.model = model
    self.year = year
    self.battery = Battery()


car = ElectricCar("Tesla", "Model S", 2022)
car.battery.get_range()
car.battery.upgrade_battery()
car.battery.get_range()