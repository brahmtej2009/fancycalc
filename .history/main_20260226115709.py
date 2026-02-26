import time,os
try:
    import shutil
    from colorama import *
    import tkinter as tk
    from tkinter import messagebox
except ImportError:
    print("Modules not downloaded, Installing...")
    os.system("pip install colorama sh")
    time.sleep(1)
    
    
os.system("clear")

just_fix_windows_console()

def get_center(text):
    
    columns = shutil.get_terminal_size().columns
    return text.center(columns)