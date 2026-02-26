# This project aint much, its just for a basic understanding for using Colorama.. Its also a handy calculator.
# This project is open source at my github for people who want to contribute.
# This project is also for my first ship at HackerClub, just for testing out stuff.


import time,os
try:
    import shutil
    from colorama import *
except ImportError:
    print("Modules not downloaded, Installing...")
    os.system("pip install colorama")
    #For any future versions, if any non-default modules are added, add them here.
    time.sleep(1)
    
    
ans=None
os.system('cls' if os.name == 'nt' else 'clear')

just_fix_windows_console()

def center(text): #Helped by AI Here
    columns = shutil.get_terminal_size().columns
    return text.center(columns)

while True:
    
    if ans!=None:
        print(Style.BRIGHT + Fore.GREEN + center(f"Past Answer was {ans}"))
    #Printing the header
    print(Fore.RED + center("=============================================="))
    print(Fore.CYAN + center("Simple Calculator"))
    print(Fore.RED + center("=============================================="))
    
    print(Fore.YELLOW + center("Please send a blank input to submit."))
    num=1
    inp=None
    nums=[]
    while inp!="":
        try:
            inp=input(Style.BRIGHT + Fore.GREEN + "[→] " +Fore.YELLOW + f"Please Enter Number {num}: ")
            if inp=="":
                break
            nums.append(int(inp))
            num+=1

        except ValueError:
            print(Fore.GREEN+ "[" +Fore.RED+"⚠︎ " + Fore.GREEN+ "]"+Fore.RED + ("Invalid input, please enter a number."))
    
    operation=input(Style.BRIGHT + Fore.GREEN + "[→] " +Fore.YELLOW + "Please enter the operation you want to perform\n:+ , - , * , /   :").lower()

    for i in nums:
        if ans==None:
            ans=i
        else:
            if operation=="+":
                ans+=i
            elif operation=="-":
                ans-=i
            elif operation=="*":
                ans*=i
            elif operation=="/":
                try:
                    ans/=i
                except ZeroDivisionError:
                    print(Fore.GREEN+ "[" +Fore.RED+"⚠︎ " + Fore.GREEN+ "]"+Fore.RED + ("Cannot divide by zero."))
                    ans=None
                    break
            else:
                print(Fore.GREEN+ "[" +Fore.RED+"⚠︎ " + Fore.GREEN+ "]"+Fore.RED + ("Invalid operation, please enter one of the following: +, -, *, /"))
                ans=None
                break
            
            
    print(Fore.GREEN + center("=============================================="))
    print(Fore.GREEN + f"Answer: {ans}")
    
    time.sleep(5)
    os.system('cls' if os.name == 'nt' else 'clear')
    
