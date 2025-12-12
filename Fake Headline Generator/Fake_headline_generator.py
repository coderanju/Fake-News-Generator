#we need to import the random module
import random
#we will create sujects(all this are objects)
subjects = [
    "Shahrukh khan",
    "virat kholi",
    "Nirmala sitaraman",
    "Balen shah",
    "A mumbai Cat",
    "A group of Monkeys",
    "Prime minister",
    "Auto Rickshaw Driver from Rampur"
]
#Now,we will create Actions
actions = [
    "Launches",
    "cancels",
    "dances ",
    "eats",
    "declarees war on",
    "orders",
    "Celebrates",
    "poop"

]
#Again,we will create places/things
places_or_things = [
    "at red fort",
    "in delhi metro",
    "a plate of samosa",
    "inside parliment of kathmandu",
    "at ganga ghat",
    "during NPL match",
    " on tree",
    "on road"

]
#sart the headline generation loop
while True:
    subject= random.choice(subjects)
    action= random.choice(actions)
    place_or_thing= random.choice(places_or_things)

    headline = f" BREAKING NEWS:{subject} {action} {place_or_thing}"
    print("\n"+headline)

    user_input= input("\n Do you want another headline?(yes/no)").strip().lower()#strip is used to remove the extra spaces in between the input typed by user.
    if user_input=="no":
        break
    #Now we will print a Goodbye message
print("\n Thanks for using the fake news headline generator.Have a fun day")   
