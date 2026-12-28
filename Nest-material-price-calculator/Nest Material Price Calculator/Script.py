from pathlib import Path
import os
import re 
from fractions import Fraction 
import math






from pathlib import Path
import os
import ctypes




def downloads_folder() -> Path:
    """
    Return the current user's Downloads folder on Windows.
    Always returns a Path – if the shell call fails, it falls back
    to %USERPROFILE%\Downloads.
    """
    # GUID for the Downloads folder
    FOLDERID_Downloads = ctypes.c_char_p(
        b'{374DE290-123F-4565-9164-39C4925E467B}'
    )

    try:
        shell32 = ctypes.windll.shell32
        ole32  = ctypes.windll.ole32

        path_ptr = ctypes.c_wchar_p()
        ole32.CoInitialize(None)

        # 0 == S_OK
        result = shell32.SHGetKnownFolderPath(
            ctypes.byref(FOLDERID_Downloads), 0, 0, ctypes.byref(path_ptr)
        )
        if result == 0 and path_ptr:
            return Path(path_ptr.value)
    except Exception:
        # Any problem (missing DLL, COM init failure, etc.) falls through
        pass
    finally:
        # Clean up COM if it was initialized
        try:
            ole32.CoUninitialize()
        except Exception:
            pass

    # ----- Fallback -------------------------------------------------
    # %USERPROFILE% is always defined for a logged‑in Windows user
    user_profile = os.getenv("USERPROFILE")
    if user_profile:
        return Path(user_profile) / "Downloads"

    # As a last resort, use the home directory from pathlib
    return Path.home() / "Downloads"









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
print("Welcome to the Nest Material Price Calculator!")
print("Type 'clear' at any prompt to clear the screen. Type 'quit' to exit.\n")
print("This program runs the manual calculation for nested parts to achieve a per unit cost for material. Type 'help' for more information.\n")


# Dictionary to store all variables
variables = {}


def print_variables():
    """Display all current variables and their values."""
    if not variables:
        print("\nNo variables to display.\n")
        return
    print("\n" + "="*50)
    print("CURRENT VARIABLES:")
    print("="*50)
    for i, (key, value) in enumerate(variables.items(), 1):
        print(f"{i}. {key}: {value}")
    print("="*50 + "\n")


def edit_variable():
    """Allow user to edit any variable."""
    print_variables()
    
    if not variables:
        return
    
    while True:
        try:
            choice = input("Enter the number of the variable to edit (or 'back' to return): ").strip().lower()
            
            if choice == 'back':
                return
            
            choice_num = int(choice)
            var_list = list(variables.items())
            
            if choice_num < 1 or choice_num > len(var_list):
                print(f"Invalid choice. Please enter a number between 1 and {len(var_list)}.\n")
                continue
            
            var_name, var_value = var_list[choice_num - 1]
            print(f"\nCurrent value of '{var_name}': {var_value}")
            
            new_value = input(f"Enter new value for '{var_name}': ").strip()
            
            if new_value.lower() == 'quit':
                print("Exiting the program. Goodbye!")
                exit()
            if new_value.lower() == 'clear':
                import os
                os.system('cls' if os.name == 'nt' else 'clear')
                print_variables()
                continue
            
            # Try to convert to float if possible
            try:
                variables[var_name] = parse_number(new_value)
                print(f"'{var_name}' updated to {variables[var_name]}\n")
                return
            except ValueError:
                try:
                    variables[var_name] = float(new_value)
                    print(f"'{var_name}' updated to {variables[var_name]}\n")
                    return
                except ValueError:
                    variables[var_name] = new_value
                    print(f"'{var_name}' updated to {new_value}\n")
                    return
        
        except ValueError:
            print("Invalid input. Please enter a valid number.\n")

global nest_side_1
nest_side_1 = None
global nest_side_2
nest_side_2 = None
global total_square_inches
total_square_inches = float(0)

if __name__ == '__main__':
   

   while True:
   

    



    def help():
     print("\nThis program is the digital version of a manual calculation used mainly in big assemblies to calculate a per unit material cost.\n The format of the manual calculation is" \
        " as follows. \n total square inches of used nest space * thickness of material * weight per square inch * cost per pound = total material cost." \
        "\n This program will ask you a series of questions to get to this final number. \n" \
        "By using this software you agree that all software is owned by A-B Computing and your license to use it can be revoked at any time for any  reason.\n")
        
    

    

    

    

    # Get assembly_qty (with inner loop to avoid restart)
    while True:
        assembly_qty = input("Enter the number of units you are quoting: ")
        if assembly_qty.lower() == 'quit':
            print("Exiting the program. Goodbye!")
            exit()
        if assembly_qty.lower() == 'clear':
            os.system('cls' if os.name == 'nt' else 'clear')
            continue
        if assembly_qty.lower() == 'help':
            help()
            continue
        if assembly_qty.lower() == 'edit':
            edit_variable()
            continue
        
        try:
            assembly_qty = float(assembly_qty)
            variables['assembly_qty'] = assembly_qty
            break
        except ValueError:
            print("Invalid number. Please try again.")
            continue

    
    t1 = .313
    mild_steel = .283
    aluminum = .1
    stainless_steel = .286
    ar400 = .284
    
    

    # Get part_number (with inner loop to avoid restart)
    while True:
        part_number = str(input("\nEnter the part number: "))
        if part_number.lower() == 'quit':
            print("Exiting the program. Goodbye!")
            exit()
        if part_number.lower() == 'clear':
            os.system('cls' if os.name == 'nt' else 'clear')
            continue
        if part_number.lower() == 'help':
            help()
            continue
        if part_number.lower() == 'edit':
            edit_variable()
            continue
        
        variables['part_number'] = part_number
        break

    # Get length1 (with inner loop to avoid restart)
    while True:
        

        while True:
            if nest_side_1 is None:
                nest_side_1 = 0
            else:
                nest_side_1 = nest_side_1
            
            side_length_input = input("\nEnter the first side of the nest in inches: ")
            if side_length_input.lower() == 'quit':
                print("Exiting the program. Goodbye!")
                exit()
            if side_length_input.lower() == 'clear':
                os.system('cls' if os.name == 'nt' else 'clear')
                continue
            if side_length_input.lower() == 'help':
                help()
                continue
            if side_length_input.lower() == 'edit':
                edit_variable()
                continue
            try:
                nest_side_1 = nest_side_1 + parse_number(side_length_input)
                variables['nest_side_1'] = nest_side_1
                break
            except ValueError:
                print("Invalid number for length. Examples: '5', '5.2', '5,2', '3/4'. Try again.")
                continue

        


    # Get length2 (with inner loop to avoid restart)
        while True:
            if nest_side_2 is None:
                nest_side_2 = 0
            else:
                nest_side_2 = nest_side_2
            side_length_2 = input("\nEnter the second side of the nest in inches: ")
            if side_length_2.lower() == 'quit':
                print("Exiting the program. Goodbye!")
                exit()
            if side_length_2.lower() == 'clear':
                os.system('cls' if os.name == 'nt' else 'clear')
                continue
            if side_length_2.lower() == 'help':
                help()
                continue
            if side_length_2.lower() == 'edit':
                edit_variable()
                continue
            try:
                nest_side_2 = nest_side_2 + parse_number(side_length_2)
                variables['nest_side_2'] = nest_side_2
                break
            except ValueError:
                print("Invalid number for length. Examples: '5', '5.2', '5,2', '3/4'. Try again.")
                continue

        sq_in = variables['nest_side_1'] * variables['nest_side_2']
        total_square_inches = total_square_inches + sq_in
        variables['total_square_inches'] = total_square_inches
        nest_side_1 = 0
        nest_side_2 = 0


        additonal_sheets = input("\nWould you like to add another sheet to the calculation? (yes/no): ").lower()
        if additonal_sheets == 'no':
            break
        elif additonal_sheets == 'yes':
            continue
    # Get thickness (with inner loop to avoid restart)
    while True:
        thickness_input = input("\nEnter the thickness of the material in inches: ")
        if thickness_input.lower() == 'quit':
            print("Exiting the program. Goodbye!")
            exit()
        if thickness_input.lower() == 'clear':
            os.system('cls' if os.name == 'nt' else 'clear')
            continue
        if thickness_input.lower() == 'help':
            help()
            continue
        if thickness_input.lower() == 'edit':
            edit_variable()
            continue
        try:
            thickness = parse_number(thickness_input)
            variables['thickness'] = thickness
            break
        except ValueError:
            print("Invalid number for length. Examples: '5', '5.2', '5,2', '3/4'. Try again.")
            continue
    # Get material_type (with inner loop to avoid restart)
    while True:
        material_type = input("\nEnter the material type (mild steel = 1, aluminum = 2, stainless steel = 3, T1 = 4, AR400 = 5): ").lower()
        if material_type.lower() == 'quit':
            print("Exiting the program. Goodbye!")
            exit()
        if material_type.lower() == 'clear':
            os.system('cls' if os.name == 'nt' else 'clear')
            continue
        if material_type.lower() == 'help':
            help()
            continue
        if material_type.lower() == 'edit':
            edit_variable()
            continue
        if material_type == '1' or material_type == 'mild steel':
            weight_per_square_inch = mild_steel
            variables['material_type'] = 'mild steel'
            break
        elif material_type == '2' or material_type == 'aluminum':
            weight_per_square_inch = aluminum
            variables['material_type'] = 'aluminum'
            break
        elif material_type == '3' or material_type == 'stainless steel':
            weight_per_square_inch = stainless_steel
            variables['material_type'] = 'stainless steel'
            break
        elif material_type == '4' or material_type == 't1':
            weight_per_square_inch = t1
            variables['material_type'] = 'T1'
            break
        elif material_type == '5' or material_type == 'ar400':
            weight_per_square_inch = ar400
            variables['material_type'] = 'AR400'
            break
        else:
            print("Invalid material type. Please try again.")
            continue
    
    variables['weight_per_square_inch'] = weight_per_square_inch
    print("\nPlease reference your most recent quote for the sheet size you are using.\nYou will now enter the cost and weight for one sheet.")
    
    # Get sheet_cost (with inner loop to avoid restart)
    while True:
        sheet_cost_input = input("\nEnter the cost of one sheet of material: ")
        if sheet_cost_input.lower() == 'quit':
            print("Exiting the program. Goodbye!")
            exit()
        if sheet_cost_input.lower() == 'clear':
            os.system('cls' if os.name == 'nt' else 'clear')
            continue
        if sheet_cost_input.lower() == 'help':
            help()
            continue
        if sheet_cost_input.lower() == 'edit':
            edit_variable()
            continue
        try:
            sheet_cost = parse_number(sheet_cost_input)
            variables['sheet_cost'] = sheet_cost
            break
        except ValueError:
            print("Invalid number. Examples: '5', '5.2', '5,2', '3/4'. Try again.")
            continue
    # Get sheet_weight (with inner loop to avoid restart)
    while True:
        sheet_weight_input = input("\nEnter the weight of one sheet of material in pounds: ")
        if sheet_weight_input.lower() == 'quit':
            print("Exiting the program. Goodbye!")
            exit()
        if sheet_weight_input.lower() == 'clear':
            os.system('cls' if os.name == 'nt' else 'clear')
            continue
        if sheet_weight_input.lower() == 'help':
            help()
            continue
        if sheet_weight_input.lower() == 'edit':
            edit_variable()
            continue
        try:
            sheet_weight = parse_number(sheet_weight_input)
            variables['sheet_weight'] = sheet_weight
            break
        except ValueError:
            print("Invalid number. Examples: '5', '5.2', '5,2', '3/4'. Try again.")
            continue
    
    sheet_cost = variables.get('sheet_cost')
    price_per_pound = float(sheet_cost / sheet_weight)
    price_per_pound = round(price_per_pound, 2)
    variables['price_per_pound'] = price_per_pound

    #calculation
    print("\nCalculating the material cost . . .\n")
    
    print("Total square inches of nest space: ", total_square_inches)
    total_material_cost = total_square_inches * variables['thickness'] * variables['weight_per_square_inch'] * variables['price_per_pound']
    total_material_cost = round(total_material_cost, 2)
    variables['total_material_cost'] = total_material_cost
    print("Cost per pound of material: $", variables['price_per_pound'])
    print("\nTotal material cost for ", variables['assembly_qty'], " assemblies: $", total_material_cost)
    per_unit_cost =  total_material_cost / variables['assembly_qty']
    per_unit_cost = round(per_unit_cost, 2)
    variables['per_unit_cost'] = per_unit_cost
    print("\nPer unit material cost: $", per_unit_cost, "\n")


        #Next assembly operation
    file_name = str(variables['part_number']) + ".txt"
    

        # ------------------- Use the function -------------------
    download_dir = downloads_folder()          # always a Path, never None
    output_file = download_dir / file_name

# Ensure the folder exists (normally it does)
    download_dir.mkdir(parents=True, exist_ok=True)

        

        #output_file.write_text("Total square inches:\n", total_square_inches, "\nTotal material cost for ", assembly_qty, " assemblies: $", total_material_cost, "\nPer unit material cost: $", per_unit_cost, "\n", encoding="utf-8")
    with output_file.open("a", encoding="utf-8") as f:
        f.write(f"Part Number: {variables['part_number']}\n")
        f.write(f"Material Thickness: {variables['thickness']}\n")
        f.write(f"Total square inches: {variables['total_square_inches']}\n")
        f.write(f"Total material cost for {variables['assembly_qty']} assemblies: ${variables['total_material_cost']}\n")
        f.write(f"Per unit material cost: ${variables['per_unit_cost']}\n\n")
    print(f"Saved to {output_file}")    
    variables.clear()
    nest_side_1 = None
    nest_side_2 = None

        # to convert to a .exe use: python3 -m PyInstaller --onefile --name "NMPC" "Script.py"
