import tkinter as tk
from tkinter import ttk
from tkinter.messagebox import showerror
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
            raise showerror('empty', 'Input cannot be empty.')
        s = s.strip()
        if s == '':
            raise showerror('empty', 'Input cannot be empty.')
    
    # Handle mixed numbers like '7 1/8' BEFORE comma replacement
        if ' ' in s:
            parts = s.split()
            if len(parts) == 2:
                try:
                    whole = float(parts[0])
                    frac = float(Fraction(parts[1]))
                    return whole + frac
                except Exception:
                    raise showerror('invalid mixed number', 'Please enter a valid mixed number format.')
    
    # NOW replace comma with dot for decimal support
        s = s.replace(',', '.')
    
    # support simple fractions like '3/4'
        if '/' in s:
            try:
                return float(Fraction(s))
            except Exception:
                raise showerror('invalid fraction', 'Please enter a valid fraction format.')
        try:
            return float(s)
        except Exception:
            raise showerror('invalid number', 'Please enter a valid number format.')

class inputframe(ttk.Frame):

    
    

    def __init__(self, container):
        super().__init__(container)
        self.create_main_frame()

    def create_main_frame(self):
        #create main frame
        main_frame = tk.Frame(self, height=500, bg='lightblue')
        main_frame.grid(row=0, column=1)
        Input_1 = 0.0
        
        # changing to second frame
        def next_input(event):
            global Input_1
            
            Input_1 = Intput_box.get()
            Input_1 = parse_number(Input_1)
            Input_1 = float(Input_1)

            
            # final calculation function
            def final_calculation(event):
                Input_2 = second_input.get()
                Input_2 = parse_number(Input_2)
                print("length " , float(Input_2) , "\n")

                



                if Input_2 == '':
                    showerror('Error', 'Input box is empty!')
                else:
                    width = float(Input_1) + .5
                    length = float(Input_2) + .5

                    result = width * length
                    print("Total Sq in =" , result)
                    print("\nNext Calculation: \n")
                    Result_label.grid(row=0, column=0)
                    length_Label.grid_remove()
                    
                    Result_label.config(text=f'Result: {result}')
                    reset_button.bind('<Return>', lambda e: reset())
                    reset_button.focus()

            #reset function
            def reset():
                second_frame.grid_forget()
                main_frame.grid(row=0, column=1)
                Intput_box.delete(0, tk.END)
                Intput_box.focus()
                Result_label.config(text='Result:')

            #change function
            if Input_1 == '':
                showerror('Error', 'Input box is empty!')
            else: 
                main_frame.grid_forget()
                
                second_frame.grid(row=0, column=0)
                
                second_input = tk.Entry(second_frame)
                second_input.grid(row=1, column=0)
                second_input.focus()
                length_Label = tk.Label(second_frame, text='Enter length in inches', bg='lightblue')
                length_Label.grid(row=0, column=0)
                reset_button = tk.Button(second_frame, text='Reset', command=reset)
                reset_button.grid(row=3, column=3, pady=5, padx=5)
                print("Width " , float(Input_1) , "\n")
            second_input.bind('<Return>', final_calculation)
            
                
            
        #Title on main frame
        Title = tk.Label(main_frame, text='Enter width in inches', bg='lightblue')
        Title.grid(row=0, column=0)
        #Input box on main frame
        Intput_box = tk.Entry(main_frame)
        Intput_box.grid(row=2, column=0)
        Intput_box.bind('<Return>', next_input)
        next_button = tk.Button(main_frame, command=next_input, text='Next')
        next_button.grid(row=3, column=3, pady=5, padx=5)
        next_button.bind('<Return>', next_input)
        
        #create second frame
        second_frame = tk.Frame(self, bg='lightblue')

       
        #result label
        Result_label = tk.Label(second_frame, text='Result:', bg='lightblue')

        

        

        main_frame.tkraise()


        
        
        


class App(tk.Tk):
    def __init__(self):
        super().__init__()
        self.title('Square Inch Calculator')
        self.geometry('300x150+100+100')
        self.iconbitmap('Assets\icon.ico')
        self.configure(bg='lightblue')
        self.create_frames()
        self.logo = tk.PhotoImage(file='Assets\logo.png')
        self.logo_label = tk.Label(self, image=self.logo, bg='lightblue')
        self.logo_label.grid(row=0, column=0, padx=10, pady=10)
        info_button = tk.Button(self, text='About', command=self.launch_info)
        info_button.grid(row=3, column=0)

    def create_frames(self):
        input_frame = inputframe(self)
        input_frame.grid(row=0, column=1, padx=10, pady=10)
    def launch_info(self):
        
        info = tk.Tk()
        info.title('About')
        
        info.iconbitmap('Assets\icon.ico')
        info_Label = tk.Label(info, text="Square Inch Calculator\nVersion 1.0\nCopyright 2025 A-B Computing\nCreated by Azariah B.\nThis Calculator was designed specifically for use by Finn-Kool Inc\n" \
        "Use this calculator to calculate material usage for plate parts.\nThis Calculator will automatically add .5 of an inch to the \nwidth and length per Finn-Kool Calculation standards.\n" \
        "Enter the width followed by hitting enter. Then enter the length and hit enter.\n This will provide a result and log it in the terminal. To run a new calculation hit reset.\n" \
        "Hopefully this calculator increases your productivity!\nBlessings!\n-Azariah B.", bg='lightblue')
        info_Label.pack(padx=10, pady=10)
        
        

    
        












if __name__ == '__main__':
    app = App()
    app.mainloop()

    # py -m PyInstaller --onefile --name "Square inch calc gui" "GUI.py" --icon "Assets\icon.ico"