import os
from fractions import Fraction
import math



def parse_number(s: str) -> float:
    """Parse a user input number string to float.

    Accepts:
    - integers/floats (e.g. '5', '5.2')
    - comma decimals (e.g. '5,2')
    - simple fractions (e.g. '3/4')
    - mixed numbers (e.g. '7 1/8')
    Raises ValueError on invalid input or empty string.
    """
    if s is None:
        raise ValueError('empty')
    s = s.strip()
    if s == '':
        raise ValueError('empty')
    
    # Handle mixed numbers like '7 1/8' BEFORE comma replacement
    if ' ' in s:
        parts = s.split()
        if len(parts) == 2:
            try:
                whole = float(parts[0])
                frac = float(Fraction(parts[1]))
                return whole + frac
            except Exception:
                raise ValueError('invalid mixed number')
    
    # NOW replace comma with dot for decimal support
    s = s.replace(',', '.')
    
    # support simple fractions like '3/4'
    if '/' in s:
        try:
            return float(Fraction(s))
        except Exception:
            raise ValueError('invalid fraction')
    try:
        return float(s)
    except Exception:
        raise ValueError('invalid number')
    

print("Copyright 2025 A-B Computing\n")
print("Welcome to Azariah's Stick Part Length Calculator!\n\nV.1.1.0\n")
print("Type 'clear' at any prompt to clear the screen. Type 'quit' to exit.\n")

if __name__ == '__main__':
    
    stick_Length = float(0)

    while True:

        print("\nPlease select whether this part is routed to just the saw or the saw and the lathe \n1. Type '1' for saw only\n2. Type '2' for saw and lathe")
        routing_input = (input("\nEnter 1 or 2:\n"))


        
           

        if routing_input.lower() == 'quit':
            print('Goodbye.')
            raise SystemExit
        if routing_input.lower() == 'clear':
            os.system('cls' if os.name == 'nt' else 'clear')
            routing_input = input("Please select whether this part is routed to just the saw or both the saw and the lathe \n1. Type '1' for saw only\n2. Type '2' for saw and lathe")
        
        if routing_input == '1':
            routing_input = 1
        elif routing_input == '2':
            routing_input = 2
        elif routing_input != 1 or 2:
            print("Must enter 1 or 2. Try again.")
            continue 

        try:
            routing_input = routing_input
        except ValueError:
            print("Must enter 1 or 2. Try again.")
            routing_input = 0.0

        #stick length input
        stick_Length_input = input("Please enter the stick length in feet (or 'clear'/'quit'): ")

        # handle clear/quit commands
        if stick_Length_input.lower() == 'quit':
            print('Goodbye.')
            raise SystemExit
        if stick_Length_input.lower() == 'clear':
            os.system('cls' if os.name == 'nt' else 'clear')
            stick_Length_input = input("Please enter the stick length in feet (or 'clear'/'quit'): ")

    # parse the numeric input (accepts decimals, commas, fractions, mixed numbers)
        try:
            stick_Length = parse_number(stick_Length_input)
        except ValueError:
            print("Invalid number for stick length. Examples: '5', '5.2', '5,2', '3/4'. Try again.")
            stick_Length = 0.0

        # convert feet to inches
        if stick_Length == 40:
            stick_Length_inches = 40
            print("\nBarfeed mode enabled.\n")
        else:
            stick_Length_inches = stick_Length * 12
            print("Stick length in inches is", stick_Length_inches)

   
         
    
        part_Length = input("Please enter the part length in inches (or 'clear'/'quit'): ")
    # handle clear/quit commands
        if part_Length.lower() == 'quit':
            print('Goodbye.')
            raise SystemExit
        if part_Length.lower() == 'clear':
            os.system('cls' if os.name == 'nt' else 'clear')
            part_Length = input("Please enter the part length in inches (or 'clear'/'quit'): ")

    # parse the numeric input (accepts decimals, commas, fractions, mixed numbers)
        try:
            part_Length = parse_number(part_Length)
        except ValueError:
            print("Invalid number for stick length. Examples: '5', '5.2', '5,2', '3/4'. Try again.")
            part_Length = 0.0

        print("Showing calculation results . . .")

        if stick_Length_inches == 40:
            part_Length += .06
            print("Part length + cushion\n", part_Length)

        elif routing_input == 1:
            part_Length += .125
            print("Part length + cushion\n", part_Length)


        elif routing_input == 2:
            part_Length += .185
            print("Part length + cushion\n", part_Length)

        

        parts_per_stick = stick_Length_inches / part_Length 
        print("Parts per stick\n",parts_per_stick)

        parts_per_stick = int(parts_per_stick)
        print(parts_per_stick)

        if stick_Length == 40:
            stick_Length = stick_Length / 12
            print("Barfeed stick length in feet", stick_Length)
          
        total_feet = stick_Length / parts_per_stick
        total_feet = round(total_feet, 3)

        print("\033[92m\nPart length in feet is", total_feet, "\033[0m")


        # to convert to a .exe use: C:/Users/azari/Documents/py-apps/.venv/Scripts/python.exe -m PyInstaller --onefile --name "Stick Part Length Calculator" "stick-length calculator.py"







