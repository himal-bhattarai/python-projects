import tkinter as tk
import customtkinter as ctk
import string
import secrets

# Set the appearance mode and color theme
ctk.set_appearance_mode("dark")
ctk.set_default_color_theme("blue")

class PassGenApp(ctk.CTk):
    def __init__(self):
        super().__init__()

        # Compact Window Setup - Height reduced from 520 to 450
        self.title("Pass Gen")
        self.geometry("380x450")
        self.resizable(False, False)
        
        # State variables
        self.password = ""

        # Main Container
        self.main_container = ctk.CTkFrame(self, fg_color="transparent")
        self.main_container.pack(fill="both", expand=True, padx=20, pady=(15, 10))

        # Password Display Card - FIXED HEIGHT to prevent layout shift
        self.display_card = ctk.CTkFrame(self.main_container, fg_color="#242424", corner_radius=15, 
                                        border_width=1, border_color="#333333", height=130)
        self.display_card.pack(fill="x", pady=(5, 15))
        self.display_card.pack_propagate(False) # Prevents frame from shrinking/growing
        
        self.pass_label = ctk.CTkLabel(self.display_card, text="", 
                                       font=ctk.CTkFont(family="Courier", size=18, weight="bold"), 
                                       wraplength=300)
        self.pass_label.pack(expand=True, padx=15, pady=(15, 5))

        self.strength_label = ctk.CTkLabel(self.display_card, text="Strong", 
                                           font=ctk.CTkFont(size=11, weight="bold"), text_color="#4CAF50")
        self.strength_label.pack(pady=(0, 15))

        # Controls Section
        self.controls_frame = ctk.CTkFrame(self.main_container, fg_color="transparent")
        self.controls_frame.pack(fill="x")

        # Length Slider
        self.len_label = ctk.CTkLabel(self.controls_frame, text="Length: 16", font=ctk.CTkFont(size=12, weight="bold"))
        self.len_label.pack(anchor="w")
        
        self.len_slider = ctk.CTkSlider(self.controls_frame, from_=8, to=32, number_of_steps=24, command=self.update_len_text)
        self.len_slider.pack(fill="x", pady=(5, 10))
        self.len_slider.set(16)

        # Switches Container (2x2 Grid Layout for "Flex" feel)
        self.switches_frame = ctk.CTkFrame(self.controls_frame, fg_color="transparent")
        self.switches_frame.pack(fill="x", pady=0)
        self.switches_frame.grid_columnconfigure((0, 1), weight=1)

        self.use_upper = ctk.CTkSwitch(self.switches_frame, text="Upper", command=self.generate_password)
        self.use_upper.grid(row=0, column=0, pady=5, sticky="w")
        self.use_upper.select()

        self.use_lower = ctk.CTkSwitch(self.switches_frame, text="Lower", command=self.generate_password)
        self.use_lower.grid(row=0, column=1, pady=5, sticky="w")
        self.use_lower.select()

        self.use_digits = ctk.CTkSwitch(self.switches_frame, text="Numbers", command=self.generate_password)
        self.use_digits.grid(row=1, column=0, pady=5, sticky="w")
        self.use_digits.select()

        self.use_symbols = ctk.CTkSwitch(self.switches_frame, text="Symbols", command=self.generate_password)
        self.use_symbols.grid(row=1, column=1, pady=5, sticky="w")
        self.use_symbols.select()

        # Action Buttons - SINGLE ROW
        self.actions_frame = ctk.CTkFrame(self.main_container, fg_color="transparent")
        self.actions_frame.pack(fill="x", pady=(20, 0))
        self.actions_frame.grid_columnconfigure((0, 1), weight=1)

        self.copy_button = ctk.CTkButton(self.actions_frame, text="Copy", 
                                        height=40, fg_color="#333333", hover_color="#444444",
                                        command=self.copy_to_clipboard)
        self.copy_button.grid(row=0, column=0, padx=(0, 5), sticky="ew")

        self.gen_button = ctk.CTkButton(self.actions_frame, text="Refresh", 
                                        height=40, font=ctk.CTkFont(weight="bold"),
                                        command=self.generate_password)
        self.gen_button.grid(row=0, column=1, padx=(5, 0), sticky="ew")

        # Initial Load
        self.generate_password()

    def update_len_text(self, value):
        self.len_label.configure(text=f"Length: {int(value)}")
        self.generate_password()

    def generate_password(self):
        pool = ""
        if self.use_upper.get(): pool += string.ascii_uppercase
        if self.use_lower.get(): pool += string.ascii_lowercase
        if self.use_digits.get(): pool += string.digits
        if self.use_symbols.get(): pool += string.punctuation

        if not pool:
            self.pass_label.configure(text="Select options")
            self.strength_label.configure(text="Invalid", text_color="#e74c3c")
            return

        length = int(self.len_slider.get())
        self.password = ''.join(secrets.choice(pool) for _ in range(length))
        self.pass_label.configure(text=self.password)
        
        if length < 10:
            self.strength_label.configure(text="Weak", text_color="#e74c3c")
        elif length < 14:
            self.strength_label.configure(text="Medium", text_color="#f1c40f")
        else:
            self.strength_label.configure(text="Strong", text_color="#4CAF50")

    def copy_to_clipboard(self):
        self.clipboard_clear()
        self.clipboard_append(self.password)
        self.copy_button.configure(text="Copied!", fg_color="#2ecc71")
        self.after(1000, lambda: self.copy_button.configure(text="Copy", fg_color="#333333"))

if __name__ == "__main__":
    app = PassGenApp()
    app.mainloop()