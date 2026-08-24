def  square_root(num:int):
  """
  This fuction is for the square root of a number. #docstring
  """
  square_root = num ** (1/2)
  return square_root

  # Three functions that will use the styling guidelines

def make_shirt(size, text):
    """This Function Make a shirt with the given size and message on it."""
    print(f"T-shirt size: {size} \n Message on T-Shirt: {text}")


def describe_city(city, country="Iceland"):
    """This Function Describe a city with the given country."""
    print(f"{city} is in {country}")


def make_album(artist, title):
    """This Function Make a album with the given artist and title."""
    album = {"artist": artist, "title": title}
    return album

# Lamda Functions using Normal Functions
def add_numbers(a, b):
    return a + b

answer = add_numbers(2, 3)
print(answer)

# Doing Same with Lambda Functions
add_numbers = lambda a, b: a + b
answer = add_numbers(2, 3)
print(answer)