# # #Page 108

# # 3-4.
# dinner_guests = ["Rita", "Abigail", "David", "Loveth", "Bonaventure", "Stephanie", "Amara"]

# for guest in dinner_guests:
#     print(f"Hi {guest}, I'd love to have you for dinner!")

# # 3-5. Changing Guest List: 

# removed_guest = "David"
# dinner_guests.remove(removed_guest)
# print(dinner_guests)
# print(f"Hi {removed_guest}, I'm sorry you can't make it.")

# dinner_guests.insert(2, "Lilian")
# print(dinner_guests)
# for guest in dinner_guests:
#     print(f"Hi {guest}, I'd love to have you for dinner!")

# # 3-6. More Guests: 
# dinner_guests.insert(0, "Charles")
# dinner_guests.insert(4, "James")
# dinner_guests.append("Victor")
# print(dinner_guests)
# for guest in dinner_guests:
#     print(f"Hi {guest}, I'd love to have you for dinner! I have a bigger table now.")


# # 3-7.
# print(dinner_guests)
# for pop_guest in range(2, len(dinner_guests)):
#     removed_guest = dinner_guests.pop()
#     print(f"Hi {removed_guest}, I'm sorry you can't make it.")

# print(dinner_guests)
# for guest in dinner_guests:
#     print(f"Hi {guest}, you are still invited for dinner!")
    

# del dinner_guests[-2:]
# print(dinner_guests)




# # 3-8. 
# location = ["Paris", "London", "Maimi", "New York", "Toronto", "Sydney"]
# print(location)

# sorted_location = sorted(location)
# print(sorted_location)

# print(location)

# reversed_sort = sorted(location, reverse=True)
# print(reversed_sort)

# print(location)


# location.reverse()
# print(location)

# location.reverse()
# print(location)


# location.sort()
# print(location)

# location.sort(reverse=True)
# print(location)


# # 3-9. 
# dinner_guests = ["Rita", "Abigail", "David", "Loveth", "Bonaventure", "Stephanie", "Amara"]
# print(f"There are {len(dinner_guests)} guests invited to dinner.")


# # 3-10. 

# tourism = ["Amazon", "Niger", "mt Kilomangaro", "Everest", "Yellowstone", "Nile", "London", "Maimi", "New York", "Canada", "Australia", "Toronto", "Sydney"]
# tourism.append("Paris")
# print(tourism)
# tourism.insert(0, "Spain")
# print(tourism)
# tourism.remove("Niger")
# print(tourism)
# tourism.pop()
# print(tourism)
# del tourism[0]
# print(tourism)
# tourism.sort()
# print(tourism)
# tourism.reverse()
# print(tourism)



# 4-3. 

# for i in range(1, 21):
#     print(i)

# # 4-4. 

# # number_list = []
# # for i in range(1, 1000001):
# #     number_list.append(i)
# # print(number_list)

# # 4-5. 

# number_list = []
# for i in range(1, 1000001):
#     number_list.append(i)
# print(min(number_list))
# print(max(number_list))
# print(sum(number_list))

# # 4-6. 

# odd_numbers = []
# for i in range(1, 21):
#     if i % 2 == 1:
#         odd_numbers.append(i)
# print(odd_numbers)


# # 4-7. 

# threes = []
# for i in range(3, 31, 3):
#     if i % 3 == 0:
#         threes.append(i)
# print(threes)

# # 4-8. 

# cubes = []
# for i in range(1, 11):
#     cubes.append(i**3)
# print(cubes)


# # 4-9. 

# cubes_list = [i**3 for i in range(1, 11)]
# print(cubes_list)




# # 4-10. 

# dinner_guests = ["Rita", "Abigail", "David", "Loveth", "Bonaventure", "Stephanie", "Amara"]
# print(f"The first three dinner guests are: {dinner_guests[:3]}")

# print(f"The middle three dinner guests are: {dinner_guests[2:5]}")


# # 4-11. 

# my_pizzas = ["Pepperoni", "Hawaiian", "Chicken", "Meat Lovers"]

# friend_pizzas = ["Margherita", "Capricciosa", "Pepperoni", "Hawaiian", "Cheese", "Chicken", "Meat Lovers"]


# my_pizzas.append("Margherita")
# print(my_pizzas)

# friend_pizzas.append("Shrimp")
# print(friend_pizzas)

# print(f"My favorite pizzas are: ")
# for pizza in my_pizzas:
#     print(pizza)

# print(f"My friend's favorite pizzas are: ")
# for pizza in friend_pizzas:
#     print(pizza)

# # 4-12. 
# my_food = ['pizza', 'falafel', 'carrot cake']
# friend_favorite_food = ['pizza', 'falafel','carrot cake', 'cannoli', 'ice cream']

# print(f"My favorite foods are: ")
# for food in my_food:
#     print(food)

# print(f"My friend's favorite foods are: ")
# for food in friend_favorite_food:
#     print(food)



# # 4-13. 
# buffet_food = ('pizza', 'chicken', 'beef', 'rice', 'pasta')

# for food in buffet_food:
#     print(food)

# buffet_food[0] = 'tacos'
# print(buffet_food)

# buffet_food = ('tacos', 'noodles', 'beef', 'rice', 'pasta')

# for food in buffet_food:
#     print(food)


# # 5-1. 

# car = 'Toyota'
# print("Is car == 'Toyota'? I predict True.")
# print(car == 'Toyota')
# print("\nIs car == 'Lexus'? I predict False.")
# print(car == 'Lexus')
# print("\nIs car == 'Audi'? I predict False.")
# print(car == 'Audi')

# Fahrenheit = 32
# Celsius = 0

# print("Is Fahrenheit == Celsius? I predict False.")
# print(Fahrenheit == Celsius)
# print("\nIs Fahrenheit != Celsius? I predict True.")
# print(Fahrenheit != Celsius)
# print("\nIs Fahrenheit > Celsius? I predict True.")
# print(Fahrenheit > Celsius)
# print("\nIs Fahrenheit < Celsius? I predict False.")
# print(Fahrenheit < Celsius)
# print("\nIs Fahrenheit >= Celsius? I predict True.")
# print(Fahrenheit >= Celsius)
# print("\nIs Fahrenheit <= Celsius? I predict False.")
# print(Fahrenheit <= Celsius)
# print("\nIs Fahrenheit == 32? I predict True.")
# print(Fahrenheit == 32)


# # 5-2. 
# car = 'Toyota'
# print("\nIs car == 'toyota'? I predict False.")
# print(car == 'toyota')
# print("\nIs car != 'toyota'? I predict True.")
# print(car != 'toyota')


# print("\nIs car.lower() == 'toyota'? I predict true.")
# print(car.lower() == 'toyota')
# print("\nIs car.lower() != 'toyota'? I predict false.")
# print(car.lower() != 'toyota')


# score = 100
# print("\nIs score == 100? I predict True.")
# print(score == 100)
# print("\nIs score != 100? I predict False.")
# print(score != 100)
# print("\nIs score > 100? I predict False.")
# print(score > 100)
# print("\nIs score < 100? I predict False.")
# print(score < 100)
# print("\nIs score >= 100? I predict True.")
# print(score >= 100)
# print("\nIs score <= 100? I predict True.")
# print(score <= 100)


# age_girl = 20
# age_boy = 18
# print("\nIs age_girl > age_boy and age_girl > 18? I predict True.")
# print(age_girl > age_boy and age_girl > 18)
# print("\nIs age_girl > age_boy or age_girl > 18? I predict True.")
# print(age_girl > age_boy or age_girl > 18)
# print("\nIs age_girl < age_boy and age_girl > 18? I predict False.")
# print(age_girl < age_boy and age_girl > 18)
# print("\nIs age_girl < age_boy or age_girl > 18? I predict True.")
# print(age_girl < age_boy or age_girl > 18)


# fruits = ['apple', 'banana', 'orange']
# print("\nIs 'apple' in fruits? I predict True.")
# print('apple' in fruits)
# print("\nIs 'mango' in fruits? I predict False.")
# print('mango' in fruits)


# print("\nIs 'banana' not in fruits? I predict False.")
# print('banana' not in fruits)
# print("\nIs 'grape' not in fruits? I predict True.")
# print('grape' not in fruits)



# # 5-3. 
# alien_color = 'green'

# print("\nChecking alien color...")
# if alien_color == 'green':
#     print("You just earned 5 points!")

# print("\nChecking alien color...")
# if alien_color == 'red':
#     print("You just earned 10 points!")

# # 5-4. 

# alien_color = 'Blue'

# if alien_color == 'green':
#     print("You just earned 5 points!")
# else:
#     print("You just earned 10 points!")

# # 5-5. 

# alien1 = 'green'
# alien2 = 'yellow'
# alien3 = 'red'

# print("\nChecking if alien1 color is green...")
# if alien1 == 'green':
#     print("You just earned 5 points!")
# elif alien1 == 'yellow':
#     print("You just earned 10 points!")
# elif alien1 == 'red':
#     print("You just earned 15 points!")

# print("\nChecking if alien2 color is yellow...")
# if alien2 == 'green':
#     print("You just earned 5 points!")
# elif alien2 == 'yellow':
#     print("You just earned 10 points!")
# elif alien2 == 'red':
#     print("You just earned 15 points!")

# print("\nChecking if alien3 color is red...")
# if alien3 == 'green':
#     print("You just earned 5 points!")
# elif alien3 == 'yellow':
#     print("You just earned 10 points!")
# elif alien3 == 'red':
#     print("You just earned 15 points!")


# # 5-6. 
# age = 33

# if age < 2:
#     print("You are a baby!")
# elif (age >= 2) and (age < 4):
#     print("You are a toddler")
# elif (age >= 4) and (age < 13):
#     print("You are a kid")
# elif (age >= 13) and (age < 20):
#     print("You are a teenager")
# elif (age >= 20) and (age < 65):
#     print("You are an adult")
# else:
#     print("You are an elder")


# # 5-8. 

# usernames = ['admin', 'Jaden', 'Alex', 'Chris', 'David']
# for username in usernames:
#     if username == 'admin':
#         print(f"Hello {username}, would you like to see a status report?")
#     else:
#         print(f"Hello {username}, thank you for logging in again.")

# # 5-9. 

# print("\nChecking if usernames list is empty...")
# if usernames:
#     for username in usernames:
#         if username == 'admin':
#             print(f"Hello {username}, would you like to see a status report?")
#         else:
#             print(f"Hello {username}, thank you for logging in again.")
# else:
#     print("We need to find some users!")


# # 5-10. 

# current_users = ['jaden', 'rita', 'alex', 'chris', 'david']

# new_users = ['james', 'chris', 'victor', 'david', 'lilian']

# print("\nChecking if new usernames are available...")
# for new_user in new_users:
#     if new_user in current_users:
#         print(f"Sorry {new_user}, that username is already taken.")
#     else:
#         print(f"Hello {new_user}, thank you for logging in again.")

# # 5-11. 

# numbers = [1, 2, 3, 4, 5, 6, 7, 8, 9]

# for number in numbers:
#     if number == 1:
#         print(f"{number}st")
#     elif number == 2:
#         print(f"{number}nd")
#     elif number == 3:
#         print(f"{number}rd")
#     else:
#         print(f"{number}th")


# # 7-4. 
# user_input = input("Enter a topping: ")
# while user_input != "quit":
#     print(f"We'll add {user_input} to your pizza.")
#     user_input = input("Enter another topping: ")
# print("Thanks for ordering!")

# # 7-5. 

# prompt = "Enter your age (Or  enter 'quit' to stop): "
# while True:
#     age = input(prompt)
#     if age == "quit":
#         break
#     age = int(age)
#     if age < 3:
#         print("You are free to watch the movie!")
        
#     elif age >= 3 and age < 12:
#         print(f"Your movie ticket is $10.")
       
#     else:
#         print(f"Your movie ticket is $15.")
       

    

# # 7-6. 
# age = ""
# while age != "quit":
#     age = input("Enter your age(or enter 'quit' to stop): ")
#     if age != "quit":
#         age = int(age)
#         if age < 3:
#             print("You are free to watch the movie!")
            
#         elif age <= 12:
#             print(f"Your movie ticket is $10.")
           
#         else:
#             print(f"Your movie ticket is $15.")


# age = ""
# Active = True
# while Active:
#     age = input("Enter your age(or enter 'quit' to stop): ")
#     if age == "quit":
#         Active = False
#     else:
#         age = int(age)
#         if age < 3:
#             print("You are free to watch the movie!")
            
#         elif age <= 12:
#             print(f"Your movie ticket is $10.")
           
#         else:
#             print(f"Your movie ticket is $15.")


# age = ""
# while True:
#     age = input("Enter your age(or enter 'quit' to stop): ")
#     if age == "quit":
#         break
#     age = int(age)
#     if age < 3:
#         print("You are free to watch the movie!")
        
#     elif age <= 12:
#         print(f"Your movie ticket is $10.")
       
#     else:
#         print(f"Your movie ticket is $15.")

# # 7-7. 
# num = 1
# while num <= 10:
#     print(num)



# # 7-8. 

# sandwich_orders = ["tuna", "chicken", "pastrami", "steak", "burger", "salad"]
# finished_sandwiches = []
# while sandwich_orders:
#   sandwich = sandwich_orders.pop()
#   print(f"I made your {sandwich} sandwich.")
#   finished_sandwiches.append(sandwich)
# print(f"Here's your finished sandwich.\n {finished_sandwiches}")  


# # 7-9. 

# sandwich_orders = ["tuna", "chicken", "pastrami", "steak","pastrami", "burger", "salad", "pastrami"]
# print(sandwich_orders)
# while "pastrami" in sandwich_orders:
#   sandwich_orders.remove("pastrami")
# print(f"We're out of pastrami! Here are the sandwiches we have left:\n {sandwich_orders}")

# # 7-10. 

# responses = {}
# polling_active = True
# while polling_active:
#     name = input("\nWhat is your name? ")
#     response = input("What would you like to do say is your dream vacation? ")
#     responses[name] = response
#     repeat = input("Would you like to let another person respond? (yes/ no) ")
#     if repeat == "no":
#         polling_active = False
# print("\n--- Poll Results ---")
# for name, response in responses.items():
#     print(f"{name} would like to go to {response}")
  

# You are given an array of integers nums and an integer target, return indices of the two numbers such that they add up to target.
# You may assume that each input would have exactly one solution, and you may not use the same element twice.
# You can return the answer in any order.

# Example 1:
# Input: nums = [2, 7, 11, 15], target = 9
# Output: [0, 1]
# Explanation: Because nums[0] + nums[1] == 9, we return [0, 1].Example 2:
# Input: nums = [3, 2, 4], target = 6
# Output: [1, 2]Example 3:
# Input: nums = [3, 3], target = 6
# Output: [0, 1]

# nums = [2, 7, 11, 15]; target = 9
# seen = {}
# for i in range(len(nums)):
#   num = nums[i]
#   if target - num in seen:
#     print([seen[target - num], i])
#     break
#   seen[num] = i

