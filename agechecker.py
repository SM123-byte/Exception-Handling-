import colorama
from colorama import Fore

try: 
    num = int(input("Enter your age: "))
    if num % 2 == 0:
        print(f"{Fore.LIGHTCYAN_EX} Your age is even")
    else:
        print(f"{Fore.MAGENTA} Your age is odd")
except ValueError:
    print(f"{Fore.LIGHTRED_EX} Your have not entered a number!")
finally:
    print(f"{Fore.LIGHTYELLOW_EX} Your age has been checked... or I think so")