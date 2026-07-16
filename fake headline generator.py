import random
subjects = ["Virat Kohli",
         "Nirmala Sitaraman",
         "Prime Minister Modi ",
         "Shahrukh khan",
         "A group of monkeys",
         "A mumbai cat",
         "Autorickshaw Driver from Delhi"]
actions = ["launches"
        ,"cancels",
        "declares war on",
        "dances with",
        "eats",
        "Celebrates",
        "orders"]
places = ["at India gate",
         "during ipl match",
         "at red fort",
         "a plate of samosas",
         "inside parliament",
         "at ganga ghat",
         "in mumbai local train"]
while True:
    subject = random.choice(subjects)
    action = random.choice(actions)
    place = random.choice(places)
    HEADLINE = f" BREAKING NEWS: {subject} {action} {place} "
    print("\n"  + HEADLINE)
    user_input=input("\nDo you want another headline?(yes/no)").strip().lower()
    if user_input=="no":
        break
print("\n Thanks for using the fake news generator.Having a fun day")


