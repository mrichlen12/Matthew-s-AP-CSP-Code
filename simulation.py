#Matthew_Richlen
#Simulations
#Challenge2
# Initial Conditions
import random
finish_line = 50  #Finish Line
tortoise_pos = 0  #Starting Position
hare_pos = 0		 #Starting Position
is_hare_asleep = False #Hare starts Awake
tortoise_win = 0
hare_win = 0
for i in range(100000):
    while tortoise_pos < finish_line and hare_pos < finish_line:
        tortoise_mov = random.randint(1,3)
        tortoise_pos = tortoise_pos +tortoise_mov
        #print(f"The tortoise has moved up {tortoise_mov} and is now at {tortoise_pos}")
        hare_asleep = random.randint(1,10)
        if hare_asleep <= 8:
            is_hare_asleep = True
            #print("The hare fell asleep!")
        else:
            is_hare_asleep = False
        if is_hare_asleep == False:
            hare_mov = random.randint(1,10)
            hare_pos = hare_pos + hare_mov
            #print(f"The hare moved up {hare_mov} and is now at {hare_pos}")
        if tortoise_pos >= 50:
            #print("The tortoise has won the race!")
            tortoise_win = tortoise_win + 1
            hare_pos = 0
            tortoise_pos = 0
            is_hare_asleep = False
            break
        elif hare_pos >= 50:
            #print("The hare has won the race!")
            hare_win = hare_win+1
            hare_pos = 0
            tortoise_pos = 0
            is_hare_asleep = False

            break
print(hare_win)
print(tortoise_win)
