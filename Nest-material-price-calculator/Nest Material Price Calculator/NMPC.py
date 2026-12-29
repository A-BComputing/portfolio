import os 
from fractions import Fraction 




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
    

#
print("Copyright 2025 A-B Computing\n")
print("Welcome to Azariah's Square Inch Calculator!")
print("Type 'clear' at any prompt to clear the screen. Type 'quit' to exit.\n")
print("This program runs the manual calculation for nested parts to achieve a per unit cost for material. Type 'help' for more information.\n")


if __name__ == '__main__':
   

   while True:

    def help():
     print("\nThis program is the digital version of a manual calculation used mainly in big assemblies to calculate a per unit material cost.\n The format of the manual calculation is" \
        " as follows. \n total square inches of used nest space * thickness of material * weight per square inch * cost per pound = total material cost." \
        "\n This program will ask you a series of questions to get to this final number. \n This program will also opperate in the current assembly you are in until you type 'new assembly'.\n")
        




    assembly_qty = input("Enter the number of units you are quoting:")
    t1 = .313
    mild_steel = .283
    aluminum = .1
    stainless_steel = .286
    ar400 = .284
    if assembly_qty.lower() == 'quit':
        print("Exiting the program. Goodbye!")
        break
    if assembly_qty.lower() == 'clear':
        os.system('cls' if os.name == 'nt' else 'clear')
        continue
    if assembly_qty.lower() == 'help':
        help()
        continue
    
    #side 1 input
    side_length_input = input("Enter the first side of the nest in inches: ")

    if side_length_input.lower() == 'quit':
        print("Exiting the program. Goodbye!")
        break
    if side_length_input.lower() == 'clear':
        os.system('cls' if os.name == 'nt' else 'clear')
        continue
    if side_length_input.lower() == 'help':
        help()
        continue
    try:
        length1 = parse_number(side_length_input)
    except ValueError:
        print("Invalid number for length. Examples: '5', '5.2', '5,2', '3/4'. Try again.")
        continue
    #side 2 imput
    side_length_2 = input("Enter the second side of the nest in inches: ")
    if side_length_2.lower() == 'quit':
        print("Exiting the program. Goodbye!")
        break
    if side_length_2.lower() == 'clear':
        os.system('cls' if os.name == 'nt' else 'clear')
        continue
    if side_length_2.lower() == 'help':
        help()
        continue
    try:
        length2 = parse_number(side_length_2)
    except ValueError:
        print("Invalid number for length. Examples: '5', '5.2', '5,2', '3/4'. Try again.")
        continue
    #thickness input
    thickness_input = input("Enter the thickness of the material in inches: ")
    if thickness_input.lower() == 'quit':
        print("Exiting the program. Goodbye!")
        break
    if thickness_input.lower() == 'clear':
        os.system('cls' if os.name == 'nt' else 'clear')
        continue
    if thickness_input.lower() == 'help':
        help()
        continue
    try:
        thickness = parse_number(thickness_input)
    except ValueError:
        print("Invalid number for length. Examples: '5', '5.2', '5,2', '3/4'. Try again.")
        continue

    # material type input
    material_type = input("Enter the material type (mild steel = 1, aluminum = 2, stainless steel = 3, T1 = 4, AR400 = 5): ").lower()
    if material_type.lower() == 'quit':
        print("Exiting the program. Goodbye!")
        break
    if material_type.lower() == 'clear':
        os.system('cls' if os.name == 'nt' else 'clear')
        continue
    if material_type.lower() == 'help':
        help()
        continue
    if material_type == '1' or material_type == 'mild steel':
        weight_per_square_inch = mild_steel
    elif material_type == '2' or material_type == 'aluminum':
        weight_per_square_inch = aluminum
    elif material_type == '3' or material_type == 'stainless steel':
        weight_per_square_inch = stainless_steel
    elif material_type == '4' or material_type == 't1':
        weight_per_square_inch = t1
    elif material_type == '5' or material_type == 'ar400':
        weight_per_square_inch = ar400
    print("Please reference your most recent quote for the sheet size you are using.\nYou will now enter the cost and weight for one sheet.")
    #sheet cost input
    sheet_cost_input = input("Enter the cost of one sheet of material: ")
    if sheet_cost_input.lower() == 'quit':
        print("Exiting the program. Goodbye!")
        break
    if sheet_cost_input.lower() == 'clear':
        os.system('cls' if os.name == 'nt' else 'clear')
        continue
    if sheet_cost_input.lower() == 'help':
        help()
        continue
    #sheet weight input
    sheet_weight_input = input("Enter the weight of one sheet of material in pounds: ")
    if sheet_weight_input.lower() == 'quit':
        print("Exiting the program. Goodbye!")
        break
    if sheet_weight_input.lower() == 'clear':
        os.system('cls' if os.name == 'nt' else 'clear')
        continue
    if sheet_weight_input.lower() == 'help':
        help()
        continue
    sheet_cost = float(sheet_cost_input)
    sheet_weight = float(sheet_weight_input)

    price_per_pound = float(sheet_cost / sheet_weight)

    #calculation
    print("\nCalculating the material cost . . .\n")
    total_square_inches = length1 * length2
    print("Total square inches of nest space: ", total_square_inches)
    total_material_cost = total_square_inches * thickness * weight_per_square_inch * price_per_pound
    print("\nTotal material cost for ", assembly_qty, " assemblies: $", total_material_cost)
    per_unit_cost = total_material_cost / float(assembly_qty)
    print("Per unit material cost: $", per_unit_cost, "\n")


    # to convert to a .exe use: python3 -m PyInstaller --onefile --name "NMPC" "NMPC.py"
