import tkinter as tk
import customtkinter as ctk

# Set the appearance mode and color theme
ctk.set_appearance_mode("dark")
ctk.set_default_color_theme("blue")

class CalculatorApp(ctk.CTk):
    def __init__(self):
        super().__init__()

        # Compact Window Setup
        self.title("Calculator")
        self.geometry("340x520")
        self.resizable(False, False)
        
        # Calculation state
        self.expression = ""
        
        # Main Container
        self.main_container = ctk.CTkFrame(self, fg_color="transparent")
        self.main_container.pack(fill="both", expand=True, padx=20, pady=20)

        # Display Section
        self.display_frame = ctk.CTkFrame(self.main_container, fg_color="#242424", corner_radius=15, 
                                         border_width=1, border_color="#333333", height=100)
        self.display_card = self.display_frame # Alias for consistency
        self.display_frame.pack(fill="x", pady=(0, 20))
        self.display_frame.pack_propagate(False)

        self.result_label = ctk.CTkLabel(self.display_frame, text="0", 
                                         font=ctk.CTkFont(size=32, weight="bold"),
                                         anchor="e")
        self.result_label.pack(fill="x", expand=True, padx=20)

        # Buttons Grid
        self.buttons_frame = ctk.CTkFrame(self.main_container, fg_color="transparent")
        self.buttons_frame.pack(fill="both", expand=True)

        # Configure grid weights for equal sizing
        for i in range(4):
            self.buttons_frame.grid_columnconfigure(i, weight=1)
        for i in range(5):
            self.buttons_frame.grid_rowconfigure(i, weight=1)

        # Button definitions: (Text, Row, Column, Color_Type)
        buttons = [
            ('C', 0, 0, 'action'), ('±', 0, 1, 'action'), ('%', 0, 2, 'action'), ('/', 0, 3, 'operator'),
            ('7', 1, 0, 'number'), ('8', 1, 1, 'number'), ('9', 1, 2, 'number'), ('*', 1, 3, 'operator'),
            ('4', 2, 0, 'number'), ('5', 2, 1, 'number'), ('6', 2, 2, 'number'), ('-', 2, 3, 'operator'),
            ('1', 3, 0, 'number'), ('2', 3, 1, 'number'), ('3', 3, 2, 'number'), ('+', 3, 3, 'operator'),
            ('0', 4, 0, 'number'), ('.', 4, 2, 'number'), ('=', 4, 3, 'equals')
        ]

        for (text, row, col, style) in buttons:
            colspan = 2 if text == '0' else 1
            self.create_button(text, row, col, colspan, style)

    def create_button(self, text, row, col, colspan, style):
        # Define colors based on style
        if style == 'operator':
            fg_color = "#1f538d"
            hover_color = "#14375e"
        elif style == 'action':
            fg_color = "#3d3d3d"
            hover_color = "#4d4d4d"
        elif style == 'equals':
            fg_color = "#2ecc71"
            hover_color = "#27ae60"
        else: # number
            fg_color = "#333333"
            hover_color = "#444444"

        btn = ctk.CTkButton(self.buttons_frame, text=text, 
                            font=ctk.CTkFont(size=18, weight="bold"),
                            fg_color=fg_color, hover_color=hover_color,
                            height=60, corner_radius=10,
                            command=lambda t=text: self.on_button_click(t))
        btn.grid(row=row, column=col, columnspan=colspan, padx=4, pady=4, sticky="nsew")

    def on_button_click(self, char):
        operators = ['+', '-', '*', '/', '.', '%']
        
        if char == 'C':
            self.expression = ""
            self.result_label.configure(text="0")
        elif char == '=':
            try:
                # Basic safety check and evaluation
                result = str(eval(self.expression.replace('×', '*').replace('÷', '/')))
                self.result_label.configure(text=result)
                self.expression = result
            except:
                self.result_label.configure(text="Error")
                self.expression = ""
        elif char == '±':
            if self.expression.startswith('-'):
                self.expression = self.expression[1:]
            else:
                self.expression = '-' + self.expression
            self.result_label.configure(text=self.expression or "0")
        elif char == '%':
            try:
                # Only apply % if there's a number and no trailing operator
                if self.expression and self.expression[-1] not in operators:
                    self.expression = str(float(self.expression) / 100)
                    self.result_label.configure(text=self.expression)
            except:
                pass
        else:
            # Prevent double operators
            if char in operators:
                if not self.expression or self.expression[-1] in operators:
                    return # Do nothing if last char was an operator or expression is empty

            if self.expression == "0" and char not in operators:
                self.expression = char
            else:
                self.expression += char
            self.result_label.configure(text=self.expression)

if __name__ == "__main__":
    app = CalculatorApp()
    app.mainloop()