import customtkinter as ctk
from rgn import rgn

ctk.set_appearance_mode("System")
ctk.set_default_color_theme("blue")


class PasswordGUI(ctk.CTk):
    def __init__(self):
        super().__init__()
        self.title("Password Generator")
        self.geometry("1000x700")

        self.tabview = ctk.CTkTabview(self)
        self.tabview.pack(expand=True, fill="both", padx=20, pady=20)

        self.tabview.add("Custom Password")
        self.tabview.add("Simple Password")

        self.tab1 = self.tabview.tab("Custom Password")
        ctk.CTkLabel(self.tab1, text="Letters:").pack(pady=5)
        self.letters_entry = ctk.CTkEntry(self.tab1, placeholder_text="e.g. 5")
        self.letters_entry.pack(pady=5)

        ctk.CTkLabel(self.tab1, text="Numbers:").pack(pady=5)
        self.numbers_entry = ctk.CTkEntry(self.tab1, placeholder_text="e.g. 3")
        self.numbers_entry.pack(pady=5)

        ctk.CTkLabel(self.tab1, text="Special Characters:").pack(pady=5)
        self.special_entry = ctk.CTkEntry(self.tab1, placeholder_text="e.g. 2")
        self.special_entry.pack(pady=5)

        self.tab1_button = ctk.CTkButton(self.tab1, text="Generate Password", command=self.generate_custom)
        self.tab1_button.pack(pady=10)

        self.tab1_result = ctk.CTkLabel(self.tab1, text="")
        self.tab1_result.pack(pady=10)

        self.tab1_copy_button = ctk.CTkButton(self.tab1, text="Copy", command=lambda: self.copy_text(self.tab1_result))

        self.tab2 = self.tabview.tab("Simple Password")
        ctk.CTkLabel(self.tab2, text="Length:").pack(pady=5)
        self.simple_entry = ctk.CTkEntry(self.tab2, placeholder_text="e.g. 8")
        self.simple_entry.pack(pady=10)

        self.letters_var = ctk.BooleanVar(value=True)
        self.numbers_var = ctk.BooleanVar(value=True)
        self.special_var = ctk.BooleanVar(value=True)

        ctk.CTkCheckBox(self.tab2, text="Letters", variable=self.letters_var).pack()
        ctk.CTkCheckBox(self.tab2, text="Numbers", variable=self.numbers_var).pack()
        ctk.CTkCheckBox(self.tab2, text="Special Characters", variable=self.special_var).pack()

        self.tab2_button = ctk.CTkButton(self.tab2, text="Generate Password", command=self.generate_simple)
        self.tab2_button.pack(pady=10)

        self.tab2_result = ctk.CTkLabel(self.tab2, text="")
        self.tab2_result.pack(pady=10)

        self.tab2_copy_button = ctk.CTkButton(self.tab2, text="Copy", command=lambda: self.copy_text(self.tab2_result))

    def generate_simple(self):
        r = rgn()
        password = r.random_simp(
            int(self.simple_entry.get()),
            bool(self.numbers_var.get()),
            bool(self.letters_var.get()),
            bool(self.special_var.get())
        )
        self.tab2_result.configure(text=password)
        self.tab2_copy_button.pack(pady=5)

    def generate_custom(self):
        r = rgn()
        password = r.randoms(
            int(self.numbers_entry.get()),
            int(self.letters_entry.get()),
            int(self.special_entry.get())
        )
        self.tab1_result.configure(text=password)
        self.tab1_copy_button.pack(pady=5)

    def copy_text(self, label):
        password = label.cget("text").strip()
        self.clipboard_clear()
        self.clipboard_append(password)



