# 9-1. 

class Restaurant:
  """This class handles restaurant related operations"""

  def __init__(self, restaurant_name, cuisine_type) -> None:
    self.restaurant_name = restaurant_name
    self.cuisine_type = cuisine_type

  def describe_restaurant(self):
    print(f"The restaurant is called {self.restaurant_name}")
    print(f"It serves {self.cuisine_type} food")

  def open_restaurant(self):
    print(f"The restaurant is open")

print("\n\n")
resturant = Restaurant("Mama Onyinye", "Local")
print(resturant.restaurant_name)
print(resturant.cuisine_type)

resturant.describe_restaurant()
resturant.open_restaurant()



# 9-2. 

print("\n\n")
restaurant1 = Restaurant("Ntachi-Osa", "Nigerian")
restaurant2 = Restaurant("La Villa", "Italian")
restaurant3 = Restaurant("The Dolphines", "Intercontinental")
restaurant1.describe_restaurant()
print("\n")
restaurant2.describe_restaurant()
print("\n")
restaurant3.describe_restaurant()



# 9-3. 

class User:
  def __init__(self, first_name, last_name, age, gender, email, phone_number):
    self.first_name = first_name
    self.last_name = last_name
    self.age = age
    self.gender = gender
    self.email = email
    self.phone_number = phone_number
  
  def describe_user(self):
    print(f"Name: {self.first_name} {self.last_name}")
    print(f"Age: {self.age}")
    print(f"Gender: {self.gender}")
    print(f"Email: {self.email}")
    print(f"Phone Number: {self.phone_number}")
  
  def greet_user(self):
    print(f"Hello {self.first_name}!")
    print(f"Nice to meet you!")
    print(f"I hope you have a great day!")

print("\n\n Users:")

user1 = User("Chidi", "Mmama", 25, "Female", "chidimma@gmail.com", "0803123456")
user1.describe_user()
user1.greet_user()

print("\n")
user2 = User("Loveth", "Ugwu", 28, "Female", "lovethugwu@gmail.com", "0803123456")
user2.describe_user()
user2.greet_user()

print("\n")
user3 = User("Chidi", "Nwachukwu", 30, "Male", "chidinwachukwu@gmail.com", "0803123456")
user3.describe_user()
user3.greet_user()

print("\n")
user4 = User("Rita", "Okeke", 22, "Female", "ritaokeke@gmail.com", "0803123456")
user4.describe_user()
user4.greet_user()

