# Part A — Basic Syntax & Variables

# Exercise 1
instructor = "Alex"
students = 30
course = "Python"

print(f"The instructor is {instructor}, there are {students} students in the {course} class!")


# Exercise 2 
students_morning = 15
students_evening = 25
print(f"Before Swap: Morning Batch = {students_morning}, Evening Batch = {students_evening}")

students_morning, students_evening = students_evening, students_morning
print(f"After Swap: Morning Batch = {students_morning}, Evening Batch = {students_evening}")


# Exercise 3
python, java, ai = 25, 18, 12
print(f"Python = {python}, Java = {java}, AI = {ai}")


# Exercise 4 

age = 21
course_rating = 4.9
course_name = "Python Programming"

print(f"{age} is of type {type(age)}")
print(f"{course_rating} is of type {type(course_rating)}")
print(f"{course_name} is of type {type(course_name)}")


# Exercise 5

instructor = "The instructor"
academy_name = "Lkhibra Academy"
slogan = "Learning Python is fun!"

sentence = f"{instructor} at {academy_name} says: \"{slogan}\""
print(sentence)


# Part B — Data Types & Conversions

# Exercise 6

age = "100"
age = int(age)
print(f"Integer value: {age}, Type: {type(age)}")

age = 42
age = str(age)
print(f"String value: {age}, Type: {type(age)}")


# Exercise 7 

float_value = 9.75
int_value = int(float_value)
print(f"Float to Int: {int_value}, Type: {type(int_value)}")

int_value = 50
float_value = float(int_value)
print(f"Int to Float: {float_value}, Type: {type(float_value)}")


# Exercise 8 

bool_value = True
int_value = int(bool_value)
print(f"True as an integer: {int_value}")

bool_value = False
int_value = int(bool_value)
print(f"False as an integer: {int_value}")


### Exercise 9 

words = ["Python", "is", "amazing"]
sentence = " ".join(words)
print(f"List to String: {sentence}")

sentence = sentence.split()
print(f"String to List: {sentence}")


# Exercise 10 

info_dict = {"name": "Lkhibra Academy", "age": 5, "language": "Python"}
keys = list(info_dict.keys())
values = list(info_dict.values())
print(f"Keys: {keys}")
print(f"Values: {values}")


# Part C — Operators & Expressions

# Exercise 11

number1 = 10
number2 = 5
number3 = 2

addition = number1 + number2
subtraction = number1 - number2
multiplication = number1 * number2
division = number2 / number3
modulus = number1 % number2

print(f"Addition: {addition}")
print(f"Subtraction: {subtraction}")
print(f"Multiplication: {multiplication}")
print(f"Division: {division}")
print(f"Modulus: {modulus}")


# Exercise 12 

num1 = 10
num2 = 5

print(f"10 > 5: {num1 > num2}")
print(f"10 < 5: {num1 < num2}")
print(f"10 == 10: {num1 == num1}")
print(f"10 != 5: {num1 != num2}")
print(f"10 >= 5: {num1 >= num2}")
print(f"10 <= 5: {num1 <= num2}")


# Exercise 13 

print(f"True and False: {True and False}")
print(f"True or False: {True or False}")
print(f"Not True: {not True}")


# Exercise 14

initial_value = 10
print(f"Initial Value: {initial_value}")

initial_value += 5
print(f"After +=: {initial_value}")

initial_value -= 3
print(f"After -=: {initial_value}")

initial_value *= 2
print(f"After *=: {initial_value}")

initial_value /= 3
print(f"After /=: {initial_value}")

initial_value %= 2
print(f"After %=: {initial_value}")


# Exercise 15 

bitnum1 = 5
bitnum2 = 3

print(f"{bitnum1} & {bitnum2} = {bitnum1 & bitnum2}")
print(f"{bitnum1} | {bitnum2} = {bitnum1 | bitnum2}")
print(f"{bitnum1} ^ {bitnum2} = {bitnum1 ^ bitnum2}")
print(f"{bitnum1} << 1 = {bitnum1 << 1}")
print(f"{bitnum1} >> 1 = {bitnum1 >> 1}")


# Part D — Conditionals

# Exercise 16 

user_input = int(input("Enter a number: "))

if user_input % 2 == 0:
    print(f"{user_input} is an even number.")
else:
    print(f"{user_input} is an odd number.")


# # Exercise 17

num1 = int(input("Enter a number: "))
num2 = int(input("Enter another number: "))
num3 = int(input("Enter the last number: "))

if num1 > num2 and num1 > num3:
    print(f"The largest number is {num1}.")
elif num2 > num1 and num2 > num3:
    print(f"The largest number is {num2}.")
else:
    print(f"The largest number is {num3}.")


# # Exercise 18

year = int(input("Enter a year: "))
if year % 4 == 0 and year % 100 != 0 or year % 400 == 0:
    print(f"{year} is a leap year.")
else:
    print(f"{year} is not a leap year.")


# # Exercise 19

score = int(input("Enter your score: "))

if score >= 90:
    grade = "A"
elif score >= 80:
    grade = "B"
elif score >= 70:
    grade = "C"
elif score >= 60:
    grade = "D"
else:
    grade = "F"

print(f"Score: {score} -> Grade: {grade}")


# Part E — String Operations & Formatting

# # Exercise 20 

email = input("Enter an email address: ")
domain = email.split("@")[1]
print(f"Domain: {domain}")


# # # Exercise 21 

review = input("Enter a review: ")
word_count = review.count("quality")
print(f"The word 'quality' appears {word_count} times.")


# Exercise 22 

titles = ("Item", "Price")
item1 = ("Laptop", 1200.99)
item2 = ("Mouse", 25.50)

COL_WIDTH = 12

print(f"{titles[0].ljust(COL_WIDTH)}{titles[1].rjust(8)}")
print("-" * (COL_WIDTH + 8))

print(f"{item1[0].ljust(COL_WIDTH)}${item1[1]:>7.2f}")
print(f"{item2[0].ljust(COL_WIDTH)}${item2[1]:>.2f}")


# Exercise 23

sentence = "Lkhibra Academy is great"
words = sentence.split()
reversed_words = words[::-1] 
output_sentence = " ".join(reversed_words)

print(output_sentence)


# Exercise 24

post = "Loving #Python and #Coding at #LkhibraAcademy"
words = post.split()

hashtags = []
for word in words:
    if word.startswith("#"):
        hashtags.append(word)

# hashtags = [word for word in words if word.startswith("#")]
print(f"Hashtags: {hashtags}")


# Exercise 25

password = input("Enter a password to validate: ")

has_min_length = len(password) >= 8
has_number = False
has_special = False
has_uppercase = False

special_characters = "!@#$%^&*(),.?\":{}|<>"

for char in password:
    if char.isdigit():
        has_number = True
    if char.isupper():
        has_uppercase = True
    if char in special_characters:
        has_special = True

if has_min_length and has_number and has_special and has_uppercase:
    print("Password Strength: Strong (Valid)")
else:
    print("Password Strength: Weak (Invalid)")
   
    if not has_min_length:
        print("- Must be at least 8 characters long.")
    if not has_uppercase:
        print("- Must include at least one uppercase letter.")
    if not has_number:
        print("- Must include at least one number.")
    if not has_special:
        print("- Must include at least one special character.")
        


# Exercise 26

messy_text = "   Hello   World  !   "

words = messy_text.split() 

cleaned_text = " ".join(words)
print(f"Cleaned Text: '{cleaned_text.replace(" !", "!")}'")



# Exercise 27

sentence = "lkhibra academy python training"
sentence = sentence.title()
print(sentence)


# Exercise 28

text = "I love Python programming"
text = text.replace("Python", "Java")
print(text)


# Exercise 29

filename = input("Enter a filename: ")
if filename.startswith("report") and filename.endswith(".pdf"):
    print("This is a valid report PDF file.")
else:
    print("This is not a valid report PDF file.")


# Mini Project — Palindrome Checker
original_text = input("Enter a word or phrase: ")

cleaned_text = original_text.lower().replace(" ", "")
reversed_text = cleaned_text[::-1]
print(f"Cleaned Text: {cleaned_text}")

if cleaned_text == reversed_text:
    print(f"{original_text} is a palindrome!")
else:
    print(f"{original_text} is not a palindrome.")



