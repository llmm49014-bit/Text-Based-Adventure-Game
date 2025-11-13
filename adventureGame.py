import os 
os.system("clear")
import time

def clear_screen():
    os.system('cls' if os.name == 'nt' else 'clear')
    
def pause(seconds):
    time.sleep(seconds)    

def start():
    clear_screen()
    print(">**********************************<")
    print("           🆒AURA SIM🆒             ")
    print(">**********************************<\n")
    pause(3)
    print("""You have school today and you are trying to keep or gain as much aura as you can. 
choose wisely so you dont lose aura.""")
    hallway()

def hallway():
    
    clear_screen()
    print(">**********************************<")
    print("           THE HALLWAY             ")
    print(">**********************************<")
    pause(3)
    
    print("""Its the start of school today, and you put on the tuffest fit you could find.
as you are walking down the hallway to get to class, a group of girls 
look at your outfit and they all say "heyy" to you.\n""")
    
    choice1 = input("Do you 'wave' to them, or do you 'joke' to make them laugh? \n")
    
    if choice1 == "joke":
        joke()
    elif choice1 == "wave":
        wave()
    else:
        print("invalid choice, try again")
        start()
def joke():
    clear_screen()
    print("""They laugh at you, they think you are very funny!.
     they ask you to say another joke but you are walking away already.\n""")
    pause(4)
    print("+ 9,000 aura ") 
    os.system('say "plus nine thousand aura"')
    pause(3)
    
    choice2 = input(" do you 'wave' and get back to class, or do you 'turn' while walking to talk to them? \n")
    
    if choice2 == "turn":
        trip()
    elif choice2 == "wave":
        kindsmile()
    else:
        print("invalid choice, try again")
        joke()
        
def trip():
    clear_screen()
    print(""" You tried to turn around and talk to them but you trip and fall in front of everyone""")
    pause(5)
    print("-15,000 aura ") 
    os.system('say "minus fifteen thousand aura"')
    pause(3)
    tryagain() 
          
def kindsmile():
    clear_screen()
    print("+10,000 aura ") 
    os.system('say "plus ten thousand aura"')
    pause(3)
    print(""" You kindly say bye to them and you walk to the lunchroom because you are hungry.
               while you are at lunch, you see people looking at you while you hold your tray""")
    pause(6)

    
    choice3 = input(" Do you 'hold' your tray with one hand, or do you 'casually' walk through the lunch line?")
    
    if choice3 == "hold":
        drop()
    elif choice3 == "casually":
        cas()
    else:
        print("invalid choice, try again")
        kindsmile()
        
def drop():
    clear_screen()
    print(""" You get distracted and you drop your food EVERYWHERE! Everyone laughs at you.""") 
    print("-11,000 aura ") 
    pause(3)
    os.system('say "minus eleven thousand aura"')
    tryagain()
    
def cas():
    clear_screen()
    print(""" You walk down to the lunch table casually and everyone thinks that you are nonchalant.
          Then, a hungry kid asks for a snack, because he cannot afford to buy food.""")
    pause(6)
    choice4 = input(" do you 'give' him food, or do you 'reject' him everything?")
    
    if choice4 == "give":
        win()
    elif choice4 == "reject":
        dirt()
    else:
        print("invalid choice, try again")
        cas()

def win():
    clear_screen()
    print(""" Everyone saw you kindly give food to the kid in need.
          They love you and you become locally famous.""")
    pause(4)
    print("+50,000 Aura")
    os.system('say "plus fifty thousand aura"')
    pause(3)
    tryagain()
    
def wave():
    clear_screen()
    print("""They wave back and smile alot at you, you wanna make them happier but you dont know what to do.\n""")
    pause(5)
    print("+8,000 Aura")
    os.system('say "plus eight thousand aura"')
    pause(3)
    
    choice5 = input("Do you 'yell' a joke out in the hallway, or do you 'keep' walking?")
    
    if choice5 == "yell":
        yell()
    elif choice5 == "keep":
        keep()
    else:
        print("invalid choice, try again")
        wave()
        
def yell():
    clear_screen()
    print("""You decided to yell a joke in the middle of the hall.
          unknowingly, there was a teacher right in front of you. 
          you hit him accidentally and you get in trouble in front of everyone.""")
    pause(8)
    print(" -22,000 Aura")
    os.system('say "minus twenty two thousand aura"')
    pause(3)
    tryagain()
  
def keep():
    kindsmile()
    
def dirt():
    clear_screen()
    print("""Everyone around you thinks you are a loser for leaving the kid hungry.
          You are hated by everyone.""")
    pause(5)
    print(" -67,000 Aura")
    os.system('say "minus sixty seven thousand aura"')
    pause(3)
    tryagain()
    
def tryagain():
    clear_screen()
    print(" It can NOT be this hard to gain aura 🥀💔")
    pause(3)
    tryagainn = input("Do you wanna try again? yes/no ").lower()
    
    if tryagainn == "yes":
        start()
    elif tryagainn == "no":
        print("Thank you for playing this adventure game!")            
    else:
        print("Invalid choice, try again.")
        tryagain()
            
        
start()
        
    
        
            
    
        
            
        
           
                       