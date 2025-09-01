# import the random module

import random

#create subjects

subjects = [
    "Salman Khan",
    "Aamir Khan",
    "Amitabh Bachchan",
    "Hrithik Roshan",
    "Ranbir Kapoor",
    "Deepika Padukone",
    "Alia Bhatt",
    "Priyanka Chopra",
    "Rajnikanth",
    "Akshay Kumar"
]


actions = [
    "eats",
    "drinks",
    "dances",
    "sings",
    "acts",
    "travels",
    "orders",
    "cancels",
    "jumps",
    "laughs",
    "runs",
    "teaches",
    "wins",
    "loses",
    "smiles"
]

place_or_things = [
    "at Red Fort",
    "in Mumbai local train",
    "at Ganga Ghat",
    "at India Gate",
    "in a movie theater",
    "at a cricket stadium",
    "in a crowded market",
    "at the Taj Mahal",
    "in a college canteen",
    "at the airport"
]


# start the headline genaration loop

while True:
    subject = random.choice(subjects)
    actions = random.choice(actions)
    place_or_things = random.choice(place_or_things)

    headline = f" BREAKING NEWS: {subject} {actions} {place_or_things}"

    print("\n" + headline)

user_input = input("\ndo you want another headline ? (yes/no)").strip().lower()
if user_input == "no":
    break

print("\nGood bye. Have a fun")