#Matthew_Richlen
#Madlibs
#Init
import random
#Funtions
def madlibs():
    noun1 = input("give me a noun or 'random' for a random word: ")
    noun2 = input("give me a person or 'random' for a random word: ")
    verb1 = input("give me a verb that ends in s (runs, swims, walks, etc) or 'random' for a random word: ")
    place1 = input("give me a place or 'random' for a random word: ")
    person1 = input("give me another person or 'random' for a random word: ")
    line = input("Give me a sentence that someone would say to look cool or 'random' for a random word: ")

    noun2_ex = ["PLANE", "CHAIR", "CAMERA", "DOG"]
    noun1_ex = ["DOG", "TEACHER", "CITY", "PARIS"]
    verb1_ex = ["HELPS","DANCES","DRINKS", "CATCHES"]
    place1_ex = ["CHICAGO", "LONDON", "JONES", "FLACOS TACOS"]
    person1_ex = ["TJ", "Jordan Love", "PCA", "AJ Green (Dairy Bird)"]
    line_ex = ["Yo I'm tuff bro", "Chill on me brody", "Yo uncle chill uncle", "Uncle"]

    if noun1.lower() == "random":
        noun1 = random.choice(noun1_ex)
    if noun2.lower() == "random":
        noun2 = random.choice(noun2_ex)
    if verb1.lower() == "random":
        verb1 = random.choice(verb1_ex)
    if place1.lower() == "random":
        place1 = random.choice(place1_ex)
    if person1.lower() == "random":
        person1 = random.choice(person1_ex)
    if line.lower()== "random":
        line = random.choice(line_ex)
    place1 = place1.upper()
    noun1 = noun1.upper()
    noun2 = noun2.upper()
    verb1 = verb1.upper()
    person1 = person1.upper()
    line = line.upper()
    print(f""" ParsaShoots walks into {place1} with his {noun1}. Suddenly he sees {noun2} and {person1}. He says, "Yooooo let me flick you up my guy."
{person1} says, "{line}. Parsa is overjoyed and {verb1} the whole game.""" )


#Main
madlibs()
