#AP Computer Science Principle Create Project
#The purpose of my program is to provide a fun game for basketball fans to simulate their own Career in the NBA
#Basketball_Career_Creator
#Initialize
import pandas as pd
import random
data = pd.read_csv('nba.csv')
Id = data['id'].tolist()
conference = data['Conference'].tolist()
division = data['Division'].tolist()
team = data['Team'].tolist()
location = data['Location'].tolist()
arena = data['Arena'].tolist()
chips = data['Championship wins'].tolist()
image = data['Image'].tolist()
positions = ["PG","SG","SF","PF","C"]
season_stats = []
name = []
name_position = []
attributes = [0,0,0,0,0,0,0]
player_stats = [0,0,0,10,0,0]
year = 2026
month = 1
draft_pick = []
team_pick = []
#Functions
def player():
    while True:
        x = input("Please enter a name for your NBA player: ")
        print("                                                          ")
        y = input(f"You have entered the name '{x}', are you sure you would like to choose this as your name?(Y/N): ")
        print(" ")
        y = y.upper()
        if y == "Y" or y == "YES":
            print(f"Congrats, the name of your NBA player is '{x}'")
            print(" ")
            print("------------------------------------------------------")
            name.append(x)
            break
        elif y == "N" or y == "NO":
            continue
        else:
            print("Please enter a valid input.")
            continue
def position(z):
    while True:
        print(" ")
        sure = input(f"Are you sure you want to be {z} (y/n):")
        if sure == "y" or sure == "yes":
            print(" ")
            print(f"{name[0]} is a {z}")
            print(" ")
            print("--------------------------------------------------")
            name_position.append(z)
            break
        elif sure == "n" or sure =="no":
            continue
        else:
            print("please input valid inputs(y,n):")
            continue
def training(a):
    global month
    global year
    print("------------------------------------------------------------------")
    if a == "s":
        time1 = input(f"""Your current Shooting attribute is: {attributes[0]}, and you Point Per game is: {player_stats[0]}
                      Would you like to train your shooting for an hour?(Y,N): """)
        shooting_gain = random.randint(0,4)
        time1 = time1.lower()
        if time1 == "y" or time1 == "yes":
            print("Welcome to the shooting gym")
            print(f"{name[0]} spent 1 hour working on his shooting and increased his shooting attribute by {shooting_gain}.")
            attributes[0] = attributes[0] + shooting_gain
            player_stats[0] = player_stats[0] + (2*shooting_gain)
            print(f" Your shooting attribute is now {attributes[0]} and you now average {player_stats[0]} point per game")
            print("Thank you for visiting the shooting gym")
            print("----------------------------------------------------------------------")
            month = month + 1
            year_evolve()
        elif time1 == "n" or time1 == "no":
            print("You have left the shooting gym")
            print("----------------------------------------------------------------------")
        else:
            print("Please enter a valid input")
            print("----------------------------------------------------------------------")

    elif a == "f":
        time2 = input(f"""Your current Finishing attribute is: {attributes[1]}, and you Point Per game is: {player_stats[0]}
                      Would you like to train your finishing for an hour?(Y,N): """)
        finishing_gain = random.randint(0,4)
        time2 = time2.lower()
        if time2 == "y" or time2 == "yes":
            print("Welcome to the finishing gym")
            print(f"{name[0]} spent 1 hour working on his layups and dunks, increased his Finishing attribute by {finishing_gain}.")
            attributes[1] = attributes[1] + finishing_gain
            player_stats[0] = player_stats[0] + finishing_gain
            print(f" Your Finishing attribute is now {attributes[1]} and you now average {player_stats[0]} points per game")
            print("Thank you for visiting the finishing gym")
            print("----------------------------------------------------------------------")
            month = month + 1
            year_evolve()
        elif time2 == "n" or time1 == "no":
            print("You have left the finishing gym")
            print("----------------------------------------------------------------------")
        else:
            print("Please enter a valid input")
            print("----------------------------------------------------------------------")
    elif a == "a":#blocks+rebounds
        time3 = input(f"""Your current Athleticism attribute is: {attributes[2]}
                        Your Rebounds per game is: {player_stats[1]},
                        Your Blocks per game is {player_stats[4]}
                        Would you like to train your Athleticism for an hour?(Y,N): """)
        athleticism_gain = random.randint(0,2)
        time3 = time3.lower()
        if time3 == "y" or time3 == "yes":
            print("Welcome to the Athleticism gym")
            print(f"{name[0]} spent 1 hour lifting weights and doing box jumps, he increased his Athleticism attribute by {athleticism_gain}.")
            attributes[2] = attributes[2] + athleticism_gain
            player_stats[1] = player_stats[1] + (athleticism_gain*0.25)
            player_stats[4] = player_stats[4] + (athleticism_gain*0.25)
            print(f" Your Athleticism attribute is now {attributes[2]} and you now average {player_stats[1]} rebounds per game and {player_stats[4]} blocks per game")
            print("Thank you for visiting the Athleticism gym")
            print("----------------------------------------------------------------------")
            month = month + 1
            year_evolve()
        elif time3 == "n" or time1 == "no":
            print("You have left the Athleticism gym")
            print("----------------------------------------------------------------------")
        else:
            print("Please enter a valid input")
            print("----------------------------------------------------------------------")
    elif a == "bh":#Turnovers:
            e = input(f"""Your current Ball Handling attribute is: {attributes[3]}
                        training Ball Handling will decrease your Turnovers per game,
                        your Turnovers per game currectly is: {player_stats[2]}
                        Would You Like to Train Ball Handling(y,n):""")
            if e == "y" or e == "yes":
                print("Welcome to the Ball Handling Gym")
                print(f"{name[0]} spend 1 hour working on his Ball Handling Increase his attribute by 1")
                attributes[3] = attributes[3] + 1
                player_stats[2] = player_stats[2] - 1
                print(f" Your Ball Handling attribute is now {attributes[4]} and you now average {player_stats[3]} Turnovers per game")
                print("Thank you for Visting Ball Handling Gym")
                print("----------------------------------------------------------------------")
                month = month + 1
                year_evolve()
            elif e == "n" or e == "no":
                print("You left the Ball Handling Gym")
                print("----------------------------------------------------------------------")
            else:
                print("Please enter valid inputs")
                print("----------------------------------------------------------------------")
    elif a == "fs":
        e = input(f"""Your current Basketball IQ attribute is: {attributes[4]}
                     training Basketball IQ will increase your Assists per game,
                     your Assists per game currectly is: {player_stats[3]}
                     Would You Like to Train Basketball IQ(y,n):""")
        if e == "y" or e == "yes":
            print("Welcome to the Film Study Classroom")
            print(f"{name[0]} spend 1 hour working on his Basketball IQ Increase his attribute by 1")
            attributes[4] = attributes[4] + 1
            player_stats[3] = player_stats[3] + 1
            print(f" Your Basketball IQ attribute is now {attributes[4]} and you now average {player_stats[3]} Assists per game")
            print("Thank you for Visting the Film Study Classroom")
            print("----------------------------------------------------------------------")
            month = month + 1
            year_evolve()
        elif e == "n" or e == "no":
            print("You left the Film Study Classroom")
            print("----------------------------------------------------------------------")
        else:
            print("Please enter valid inputs")
            print("----------------------------------------------------------------------")
    elif a == "d":#blocks and steals:
        d = input("Do you want to work on interior defence or perimiter defence(i or p): ")
        print("---------------------------------------------------------------------------------")
        if d == "interior" or d == "i":
            r = input(f"""Your current Interior defence attribute is: {attributes[5]}
                     training Interior D will increase your Blocks per game,
                     your Blocks per game currectly is: {player_stats[4]}
                     Would You Like to Train Interior Defence(y,n):""")
            if r == "y" or r == "yes":
                print("Welcome to the Interior Defence Gym")
                print(f"{name[0]} spend 1 hour working on his Interior Defence Increase his attribute by 1")
                attributes[5] = attributes[5] + 1
                player_stats[4] = player_stats[4] + 0.5
                print(f" Your Interior Defence attribute is now {attributes[5]} and you now average {player_stats[4]} blocks per game")
                print("Thank you for Visting Interior Defence Gym")
                print("----------------------------------------------------------------------")
                month = month + 1
                year_evolve()
            elif r == "n" or r == "no":
                print("You left the Interior Defence Gym")
            else:
                print("Please enter valid inputs")
        elif d == "perimiter" or d == "p":
            t = input(f"""Your current Perimiter defence attribute is: {attributes[6]}
                    training Perimeter D will increase your steals per game,
                    your steals per game currectly is: {player_stats[5]}
                    Would You Like to Train Perimeter D(y,n):""")
            if t == "y" or t == "yes":
                print("Welcome to the Perimeter Defence Gym")
                print(f"{name[0]} spend 1 hour working on his Perimeter Defence Increase his attribute by 1")
                attributes[6] = attributes[6] + 1
                player_stats[5] = player_stats[5] + 0.25
                print(f" Your perimiter Defence attribute is now {attributes[6]} and you now average {player_stats[5]} steals per game")
                print("Thank you for Visting Perimeter Defence Gym")
                print("----------------------------------------------------------------------")
                month = month + 1
                year_evolve()
            elif t == "n" or t == "no":
                print("You left the Perimeter Defence Gym")
            else:
                print("Please enter valid inputs")
def year_evolve():
    global month
    global year
    if month == 13:
        month = month - 12
        year = year + 1
        print(f"A year has gone by and now the year is {year}")
def draft():
    print(" ")
    print("Welcome to the 2026 NBA Draft!")
    print(" ")
    pick = random.randint(1,100)
    team_number = random.randint(0,29)
    if pick < 61:
        draft_pick.append(pick)
        team_pick.append(team[team_number])
        print(f"Congrats! You have been drafted with the {draft_pick[0]} pick of the NBA draft by {team_pick[0]}.")
        print(" ")
    else:
        team_pick.append(team[team_number])
        print(f"Unfortunately you have gone undrafted in the 2026 NBA draft, but the {team_pick[0]} have decided to pick you up as a Free Agent")
        print(" ")
def menu():
    print("        ====Main Menu====")
    print("                                                  ")
    print("Welcome to the NBA Player Simulator!")
    print("                                                    ")
    print("----------------------------------------")
    print("First you need to pick a name for your player")
    print("                                                      ")
    player()
    print(" ")
    print("Next you need to pick a position for your player")
    print(" ")
    while True:
        choice = input("What position do you want to play(PG,SG,SF,PF,C):")
        choice = choice.upper()
        if choice == "PG" or choice == "SG" or choice == "SF" or choice == "PF" or choice == "C":
            position(choice)
            print("Finally you need to get into the NBA")
            print("---------------------------------------------------")
            draft()
            break
        else:
            print(" ")
            print("Please enter a valid input")
            print(" ")
            print("----------------------------------------------------------")
            print(" ")
            continue
    while True:
        global year
        print(f"You are in the {year} Season with the {team_pick[0]}")
        x = input("""Would you like to:
                    Train >> T
                    Play a Game >> P
                    Retire >> R
                    : """)
        x = x.lower()
        if x == "t":
            print("------------------------------------------")
            y = input("""Would you like to train your
                        Shooting >> S
                        Finishing >> F
                        Athleticism >> A
                        Ball Handling >> BH
                        Film Study >> FS
                        Defence >> D
                        : """)
            y = y.lower()
            if y == "s" or y == "f" or y == "a" or y == "bh" or y== "fs" or y == "d":
                training(y)
                continue
            else:
                print("------------------------------------------")
                print("Please enter a valid input")
                continue
        elif x == "p":
            print("By playing an season, you will advance one year and your stats for that year will be shown or you can look at stats from past years")
            print("-------------------------------------------------------------------------------------------------------------------------------------")
            w = input("Would you still like to play a season? (yes,no): ")
            w = w.lower()
            if w == "yes" or w =="y" :
                f = input("Would you like to play a season for your current stats or look at a past season's stats? (c,p): ")
                f = f.lower()
                if f == "c":
                    season(f)
                elif f == "p":
                    season(f)
                else:
                    print("Please enter a valid input")
                    continue
            elif w == "no" or w == "n":
                print("You have left the season playing function")
                break
            else:
                print("Please enter a valid input")
                continue
        elif x == "r":
            print(" ")
            print("----------------------------------------------------------------------")
            print("           ")
            print("By retiring you will quit the game and your stats will be printed")
            print(" ")
            print("---------------------------------------------------------------------")
            print(" ")
            if year == 2026:
                print(" ")
                print("---------------------------------------------------------------------")
                print(" ")
                print("Print You Havent Played Any Seasons Yet")
                print(" ")
                print("---------------------------------------------------------------------")
                print(" ")
            b = input("Would you still like to retire?(y,n): ")
            print(" ")
            b = b.lower()
            if b == "yes" or b == "y":
                print("---------------------------------------------------------------------")
                print(" ")
                print(f"""Here are your Stats for the {year} Season with the {team_pick[0]}:
        PPG    REB    AST    TO    STL    BLK
         {season_stats[year-2027][0]}      {season_stats[year-2027][1]}      {season_stats[year-2027][2]}     {season_stats[year-2027][3]}     {season_stats[year-2027][4]}      {season_stats[year-2027][5]}""")
                print("--------------------------------------------------------------------------------")
                print("Thank you for playing the NBA Career Creator")
                break
        else:
            print("Please enter a valid input")
            continue
def season(q):
    global year
    if q == "c" or q =="current":
        print(f"""The {year} season is over. Here is your Stats for this season:
                PPG    REB    AST    TO    STL    BLK
                 {player_stats[0]}      {player_stats[1]}      {player_stats[2]}      {player_stats[3]}     {player_stats[4]}      {player_stats[5]}""")
        season_stats.append(player_stats[:])
        year = year + 1
    elif q == "past" or q == "p":
        if len(season_stats)==0:
            print("-------------------------------------")
            print("")
            print("You havent Played any season yet.")
            print("")
            print("-------------------------------------")
            return
        old = int(input("What season do you wnt to go look at(Ex. 2026):"))
        new = old
        old = old -2026
        if old<0 or old >= len(season_stats):#checks for seasons that havent happend yet and negitive numbers
            print("-------------------------------")
            print("")
            print("That Season Doesn't Exist.")
            print("")
            print("-------------------------------")
            return
        print(f"""Here are your Stats for the {new} Season:
                PPG    REB    AST    TO    STL    BLK
                 {season_stats[old][0]}      {season_stats[old][1]}      {season_stats[old][2]}      {season_stats[old][3]}     {season_stats[old][4]}      {season_stats[old][5]}""")


#Main
menu()
#Sources of Information
#NBA Dataset
#Website Name: Code.org
#URL: https://code.org/en-US
#Dataset Source: https://www.basketball-reference.com/

