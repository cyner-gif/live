import pyfiglet
import os
import time

RED = "\033[38;2;255;0;0m"
RESET = "\033[0m"
GREEN = "\033[38;2;0;255;0m"
BLUE = "\033[38;2;0;0;255m"
YELLOW = "\033[38;2;255;255;0m"

while True:
    if os.name == "nt":
      os.system("cld")
    else:
      os.system("clear")
      
    A = pyfiglet.figlet_format("Guess")
    print(RED + A + RESET)
    B = input(BLUE + "Enter: " + RESET)
    B = B.strip()

    if B == "":
        print(GREEN + "CONGRATULATIONS! YOU HAVE GUESSED THE WORD CORRECTLY. ANSWSER WAS JUST NOTHING!" + RESET)
        time.sleep(4)
        break

    elif B == "e":
        print(YELLOW + "Exiting the game..." + RESET)
        time.sleep(4)
        break

    else:
        print(RED + "Incorrect guess. Try again!\n" + RESET)
        time.sleep(4)
