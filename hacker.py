#MatthewRichlen
#Challenge3
#Hacker
#Init
import pandas as pd
data = pd.read_csv('hacker.csv')
ID = data['Log_ID'].tolist()
IP = data['IP_Address'].tolist()
Protocol = data["Protocol"].tolist()
KB = data["Data_KB"].tolist()
time = data["Time"].tolist()
description = data["Description"].tolist()
filter = []
#Functions
def login(a):
    for i in range(len(IP)):
        if a in description[i]:
            filter.append([i])
    print(filter)
    filter.clear()
def data_stolen(b):
    for t in range(len(IP)):
        if KB[t] >= b :
            filter.append([t])
    print(filter)
    filter.clear()
def reset(c):
    for w in range(len(IP)):
        if c in description[w]:
            filter.append([w])
    print(filter)
    filter.clear()
#Main
login("Fail")
print(description[196])
data_stolen(10000)
print(data.loc[199])
reset("Reset")
print("11 Users")
