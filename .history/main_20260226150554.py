import time,os
try:
    import shutil
    from colorama import *
    import tkinter as tk
    from tkinter import messagebox
except ImportError:
    print("Modules not downloaded, Installing...")
    os.system("pip install colorama")
    time.sleep(1)
    
    
ans=None
os.system("cls")

just_fix_windows_console()

def center(text): #Done through AI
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
    
    operation=input(Style.BRIGHT + Fore.GREEN + "[→] " +Fore.YELLOW + "Please enter the operation you want to perform\n:+ , - , * , / ").lower()
    
    if operation=="*" or operation=="/":
        ans=1
    elif operation=="-":
        ans=2*nums[0]
    else:
        ans=0
    for i in nums:
        exec(f"ans={ans}{operation}{i}")
    print(Fore.GREEN + center("=============================================="))
    print(Fore.GREEN + f"Answer: {ans}")
    
    time.sleep(5)
    os.system("cls")
    