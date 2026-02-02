#1import the random module
import random
# 2 create a subject
subjects=[
    "Sharukh khan",
    "Virat kohli",
    "Rohit sharma",
    "Nirmala sitharam",
    "A Mumbai cat",
    "A group of monkeys",
    "Prime Minister modi",
    "Auto Rickshow Driver from Delhi",
    "Lonavala chikki"
]
actions=[
    "launches",
    "cancels",
    "dances with",
    "eats",
    "declares war on",
    "order",
    "celebration"
]

places_or_things=[
    "at red fort",
    "In mumbai local train",
    "A place of samosa",
    "inside parliament",
    "at ganga ghat",
    "during IPL match",
    "at india gate",
    "testy sweet"
]
#3 start the headline generation loop
while True:
    subject=random.choice(subjects)
    action=random.choice(actions)
    places_or_thing=random.choice(places_or_things)

    headline = f"BREAKING NEWS: {subject}  {action}  {places_or_thing}"
    print("\n"+headline)
    user_input=input("\n Do you want another headline  (yes/no)  ").strip().lower()
    if user_input=="no":
        break
 # print goodby msg
print("\nThanks for using the Fake News Headline Generator....... Have a fun day")