
# 9-4. Number Served: 
class Restaurant:
  """This class handles restaurant related operations"""

  def __init__(self, restaurant_name, cuisine_type) -> None:
    """Initialize the restaurant."""
    self.restaurant_name = restaurant_name
    self.cuisine_type = cuisine_type
    self.number_served = 0

  def set_number_served(self, number_served):
    """Set the number of customers served."""
    self.number_served = number_served
    print(f"The number of customers served is {self.number_served}")

  def increment_number_served(self, customers):
    """Increment the number of customers served."""
    self.number_served += customers
    print(f"The number of customers served today is {self.number_served}")

print("\n\n")


resturant = Restaurant("Mama Onyinye", "Local")
print(resturant.restaurant_name)
print(resturant.cuisine_type)
print(resturant.number_served)

resturant.number_served = 10
print(resturant.number_served)

resturant.set_number_served(10)

resturant.increment_number_served(10)



# 9-5. Login Attempts:

class User:
  def __init__(self, first_name, last_name, age, gender, email, phone_number):
    self.first_name = first_name
    self.last_name = last_name
    self.age = age
    self.gender = gender
    self.email = email
    self.phone_number = phone_number
    self.login_attempts = 0

  def describe_user(self):
    print(f"Name: {self.first_name} {self.last_name}")
    print(f"Age: {self.age}")
    print(f"Gender: {self.gender}")
    print(f"Email: {self.email}")
    print(f"Phone Number: {self.phone_number}")

  def increment_login_attempts(self):
    self.login_attempts += 1
    print(f"The number of login attempts is {self.login_attempts}")

  def reset_login_attempts(self):
    self.login_attempts = 0
    print(f"Reset login attempts: {self.login_attempts}")

print("\n\n Users:")
user1 = User("Chidi", "Mmama", 25, "Female", "chidimma@gmail.com", "0803123456")
user1.describe_user()

print("\n")
user1.increment_login_attempts()
user1.increment_login_attempts()
user1.increment_login_attempts()
print("\n")
print(f"The login attempts is {user1.login_attempts}")

print(f"\n")
user1.reset_login_attempts()
print(f"The login attempts is reset to {user1.login_attempts}")

