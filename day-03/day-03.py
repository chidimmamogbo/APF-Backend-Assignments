from pathlib import Path
# Page 247
# 8-3.


def make_shirt(size, text):
    """This Function Make a shirt with the given size and message on it."""
    print(f"T-shirt size: {size} \n Message on T-Shirt: {text}")


print("Using Positional Argument...")
make_shirt("2Xl", "Happy Wife, Happy Life")

print("\n Using Keyword Argument....")
make_shirt(size="3XL", text="I love My Life")

# 8-4.


def make_shirt(size="large", text="I love Python"):
    """This Function Make a shirt with the given size and message on it."""
    print(f"T-shirt size: {size} \n Message on T-Shirt: {text}")


make_shirt()
make_shirt(size="medium")
make_shirt(size="small", text="I love My Life")

# 8-5.


def describe_city(city, country="Iceland"):
    """This Function Describe a city with the given country."""
    print(f"{city} is in {country}")


describe_city("Reykjavik")
describe_city("Selfoss")
describe_city("Abuja", "Nigeria")


# Page 255

# 8-6.
def city_country(city, country):
    """This Function Describe a city with the given country."""
    location = f"{city}, {country}"
    return location.title()


print(city_country("santiago", "chile"))
print(city_country("Enugu", "Nigeria"))
print(city_country("london", "england"))

# 8-7. Album: Write a function called make_album() that builds a dictionary


def make_album(artist, title):
    """This Function Make a album with the given artist and title."""
    album = {"artist": artist, "title": title}
    return album


print(make_album("Michael Jackson", "Thriller"))
print(make_album("Adele", "Hello"))
print(make_album("Davido", "Gobe"))


def make_album(artist, title, number_of_songs=None):
    """This Function Make a album with the given artist and title."""
    album = {"artist": artist, "title": title}

    if number_of_songs:
        album["number_of_songs"] = number_of_songs
    return album


print(make_album("Michael Jackson", "Thriller"))
print(make_album("Adele", "Hello", 10))
print(make_album("Davido", "Gobe"))


# 8-8.

def make_album(artist, title):
    """This Function Make a album with the given artist and title."""
    album = {"artist": artist, "title": title}
    return album


while True:
    print("\nEnter an album's information.")
    print("Enter 'q' at anytime to quit.\n")

    artist = input("Artist name: ")

    if artist == "q":
        break

    title = input("Album title: ")

    if title == "q":
        break

    album = make_album(artist, title)
    print(album)


# Page 261

# 8-9.

messages = [
    "Hello, how are you?",
    "Have a great day!",
    "Keep learning Python!",
    "See you later!"
]


def show_messages(messages):
    """This Function Show a list of messages."""
    for message in messages:
        print(message)


show_messages(messages)

# 8-10.


def send_messages(messages, sent_messages):
    """This Function Send a list of messages."""
    while messages:
        current_message = messages.pop()
        print(current_message)
        sent_messages.append(current_message)


sent_messages = []

send_messages(messages, sent_messages)

print("\nMessages:")
print(messages)

print("\nSent messages:")
print(sent_messages)

# 8-11.

messages = [
    "Hello, how are you?",
    "Have a great day!",
    "Keep learning Python!",
    "See you later!"
]


def send_messages(messages, sent_messages):
    """This a function that sends a list of messages to the terminal."""
    while messages:
        current_message = messages.pop()
        print(current_message)
        sent_messages.append(current_message)


sent_messages = []

send_messages(messages[:], sent_messages)

print("\nMessages:")
print(messages)

print("\nSent messages:")
print(sent_messages)


# Page 266

# 8-12.

def make_sandwich(*items):
    """This Function Make a sandwich with the given items."""
    print("\nMaking a sandwich with:")

    for item in items:
        print(f"- {item}")


make_sandwich("bread", "chicken")
make_sandwich("bread", "egg", "cheese")
make_sandwich("bread", "beef", "lettuce", "tomato", "mayonnaise")

# 8-13.


def build_profile(first, last, **user_info):
    """This function makes a user profile"""
    user_info["first_name"] = first
    user_info["last_name"] = last
    return user_info


my_profile = build_profile(
    "Chidimma",
    "Mogbo",
    location="Enugu",
    profession="Web Developer",
    company="Meritia Enterprise"
)

print(my_profile)

# 8-14.


def make_car(manufacturer, model, **car_info):
    """This function make a car info"""
    car_info["manufacturer"] = manufacturer
    car_info["model"] = model

    return car_info


car = make_car(
    "subaru",
    "outback",
    color="blue",
    tow_package=True
)

print(car)


# Page 342

# 10-6.

try:
    number_1 = int(input("Enter the first number: "))
    number_2 = int(input("Enter the second number: "))

    result = number_1 + number_2

except ValueError:
    print("Please enter numbers only.")

else:
    print(f"The answer is {result}.")

# 10-7.

while True:
    print("Enter 'q' to quit.")
    first_input = input("Enter the first number: ")
    if first_input.lower() == "q":
        break

    try:
        number_1 = int(first_input)
        number_2 = int(input("Enter the second number: "))

    except ValueError:
        print("Please enter numbers only.")
        continue

    else:
        result = number_1 + number_2
        print(f"The answer is {result}.")


# 10-8.

files = ["cat.txt", "dog.txt"]

for filename in files:
    path = Path(filename)

    try:
        contents = path.read_text()

    except FileNotFoundError:
        print(f"Sorry, the file {filename} does not exist.")

    else:
        print(f"\nContents of {filename}:")
        print(contents)

# 10-9.

files = ["cat.txt", "dogs.txt"]

for filename in files:
    path = Path(filename)

    try:
        contents = path.read_text()

    except FileNotFoundError:
        pass

    else:
        print(f"\nContents of {filename}:")
        print(contents)


# 10-10.


files = ["alice.txt", "mona.txt", "moby_dick.txt"]

for filename in files:
    path = Path(filename)

    try:
        contents = path.read_text(encoding="utf-8")

    except FileNotFoundError:
        pass

    else:
        the_count = contents.lower().count("the")
        the_space_count = contents.lower().count("the ")

        print(f"\n{filename}")
        print(f"'the': {the_count}")
        print(f"'the ': {the_space_count}")


# Page 192

# 6-1. Person:

print("\nPerson:\n")

person = {
    "first_name": "John",
    "last_name": "Smith",
    "age": 30,
    "city": "Enugu"
}

print(person["first_name"])
print(person["last_name"])
print(person["age"])
print(person["city"])

# 6-2.

print("\nFavorite Numbers:\n")

favorite_numbers = {
    "John": 7,
    "Mary": 12,
    "David": 21,
    "Sarah": 5,
    "Michael": 10
}

print(f"John's favorite number is {favorite_numbers['John']}.")
print(f"Mary's favorite number is {favorite_numbers['Mary']}.")
print(f"David's favorite number is {favorite_numbers['David']}.")
print(f"Sarah's favorite number is {favorite_numbers['Sarah']}.")
print(f"Michael's favorite number is {favorite_numbers['Michael']}.")

# 6-3.

print("\nGlossary:\n")

glossary = {
    "variable": "A name that refers to a value stored in memory.",
    "string": "A series of characters surrounded by quotes.",
    "list": "A collection of items stored in a particular order.",
    "dictionary": "A collection of key-value pairs.",
    "loop": "A way to repeat a block of code."
}

print(f"variable:\n{glossary['variable']}\n")
print(f"string:\n{glossary['string']}\n")
print(f"list:\n{glossary['list']}\n")
print(f"dictionary:\n{glossary['dictionary']}\n")
print(f"loop:\n{glossary['loop']}\n")


# Page 201

# 6-4.

print("\nGlossary:\n")
glossary = {
    "variable": "A name that refers to a value.",
    "string": "A series of characters.",
    "list": "A collection of items in a particular order.",
    "dictionary": "A collection of key-value pairs.",
    "loop": "A way to repeat code."
}

for word, meaning in glossary.items():
    print(f"{word}:\n{meaning}\n")


print("\nGlossary2:\n")

glossary = {
    "variable": "A name that refers to a value.",
    "string": "A series of characters.",
    "list": "A collection of items in a particular order.",
    "dictionary": "A collection of key-value pairs.",
    "loop": "A way to repeat code.",
    "function": "A block of code that performs a particular task.",
    "tuple": "A collection of items that cannot be changed.",
    "integer": "A whole number.",
    "boolean": "A value that is either True or False.",
    "conditional": "A statement that allows code to make decisions."
}

for word, meaning in glossary.items():
    print(f"{word}:\n{meaning}\n")


# 6-5.

rivers = {
    "nile": "egypt",
    "amazon": "brazil",
    "mississippi": "united states"
}

for river, country in rivers.items():
    print(f"The {river.title()} runs through {country.title()}.")

print("\nRivers:")

for river in rivers:
    print(river.title())

print("\nCountries:")

for country in rivers.values():
    print(country.title())

# 6-6.

print("\nPolling:")

favorite_languages = {
    "jen": "python",
    "sarah": "c",
    "edward": "rust",
    "phil": "python",
}

people_to_poll = [
    "jen",
    "sarah",
    "michael",
    "david",
    "phil",
    "mary"
]

for person in people_to_poll:
    if person in favorite_languages:
        print(f"Thank you, {person.title()}, for responding to the poll.")
    else:
        print(f"{person.title()}, please take our favorite languages poll.")


# Page 210

# 6-7.

person_1 = {
    "first_name": "John",
    "last_name": "Smith",
    "age": 30,
    "city": "Enugu"
}

person_2 = {
    "first_name": "Mary",
    "last_name": "Johnson",
    "age": 25,
    "city": "Lagos"
}

person_3 = {
    "first_name": "David",
    "last_name": "Williams",
    "age": 35,
    "city": "Abuja"
}

people = [person_1, person_2, person_3]

for person in people:
    print(f"First name: {person['first_name']}")
    print(f"Last name: {person['last_name']}")
    print(f"Age: {person['age']}")
    print(f"City: {person['city']}")
    print()

# 6-8.

print("\nPets:")
pet_1 = {
    "animal": "cat",
    "owner": "Chidimma"
}

pet_2 = {
    "animal": "dog",
    "owner": "John"
}

pet_3 = {
    "animal": "parrot",
    "owner": "Mary"
}

pets = [pet_1, pet_2, pet_3]

for pet in pets:
    print(f"Animal: {pet['animal']}")
    print(f"Owner: {pet['owner']}")
    print()

# 6-9.

print("\nFavorite Places:")

favorite_places = {
    "Chidimma": ["Enugu", "London", "Paris"],
    "John": ["Lagos", "Dubai"],
    "Mary": ["New York"]
}

for person, places in favorite_places.items():
    print(f"{person}'s favorite places are:")

    for place in places:
        print(f"- {place}")

    print()

# 6-10.

favorite_numbers = {
    "John": [7, 21, 42],
    "Mary": [3, 10],
    "David": [5, 12, 20],
    "Sarah": [8, 15],
    "Michael": [4, 9, 16]
}

for name, numbers in favorite_numbers.items():
    print(f"{name}'s favorite numbers are:")

    for number in numbers:
        print(f"- {number}")

    print()

# 6-11.

print("\nCities:")
cities = {
    "Enugu": {
        "country": "Nigeria",
        "population": "about 1 million",
        "fact": "Enugu is known as the Coal City."
    },

    "Lagos": {
        "country": "Nigeria",
        "population": "about 15 million",
        "fact": "Lagos is a major commercial city."
    },

    "London": {
        "country": "England",
        "population": "about 9 million",
        "fact": "London is home to the River Thames."
    }
}

for city, information in cities.items():
    print(f"\n{city}:")

    print(f"  Country: {information['country']}")
    print(f"  Population: {information['population']}")
    print(f"  Fact: {information['fact']}")

# 6-12.

print("\nCities2:")
cities = {
    "Enugu": {
        "country": "Nigeria",
        "population": "about 1 million",
        "fact": "Enugu is known as the Coal City.",
        "language": "English and Igbo",
        "nickname": "Coal City"
    },

    "Lagos": {
        "country": "Nigeria",
        "population": "about 15 million",
        "fact": "Lagos is a major commercial city.",
        "language": "English and Yoruba",
        "nickname": "Centre of Excellence"
    },

    "London": {
        "country": "England",
        "population": "about 9 million",
        "fact": "London is home to the River Thames.",
        "language": "English",
        "nickname": "The Big Smoke"
    }
}

for city, information in cities.items():
    print(f"\n{city}")
    print(f"  Country: {information['country']}")
    print(f"  Population: {information['population']}")
    print(f"  Fact: {information['fact']}")
    print(f"  Language: {information['language']}")
    print(f"  Nickname: {information['nickname']}")
