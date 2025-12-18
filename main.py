#Pythonproject2
#my calculator
import sys
import time

# Nuclear option - prints 50 newlines to "push" old c>
print("\n" * 100)
from colorama import Fore, Style
banner = """
                                                
▄▄▄        ▄▄▄▄   ▄▄▄▄▄▄▄▄▄   ▄▄▄▄▄   ▄▄▄▄▄▄▄   
███      ▄██▀▀██▄ ▀▀▀███▀▀▀ ▄███████▄ ███▀▀███▄ 
███      ███  ███    ███    ███   ███ ███▄▄███▀ 
███      ███▀▀███    ███    ███▄▄▄███ ███▀▀██▄  
████████ ███  ███    ███     ▀█████▀  ███  ▀███ 
                                                
|version| 1,2|                                               """
print (banner)
name = input(Fore.RED + "Enter Your name :")
name = (Fore.GREEN + "helo {name} Thank You for using This Tool")
print (Fore.YELLOW + "~=====AsLator=====~")
print (Fore.YELLOW + "*** = answer")
print (Fore.YELLOW + "👑OWNER :ADRIAN")
print (Fore.YELLOW + "Version :1.2")
print (Fore.YELLOW + "MULTIPLICATION")
print (Fore.YELLOW + "~==================~")

number1 = int(input(Fore.GREEN + "FIRST NUMBER :"))
number2 = int(input(Fore.GREEN + "SECOND NUMBER :"))

print (Fore.GREEN + "Answer :", number1 * number2)
