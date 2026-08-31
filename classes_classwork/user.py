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
