import customtkinter as ctk
from tkinter import messagebox

from database.database import Database


class RegisterWindow(ctk.CTk):

    def __init__(self):
        super().__init__()

        self.db = Database()

        self.title("Blood Donation System - Registration")
        self.state("zoomed")
        self.configure(fg_color="white")

        # ================= LEFT PANEL =================

        left = ctk.CTkFrame(
            self,
            width=420,
            fg_color="#c8102e",
            corner_radius=0
        )

        left.pack(
            side="left",
            fill="y"
        )

        left.pack_propagate(False)

        ctk.CTkLabel(
            left,
            text="🩸",
            font=("Arial", 90)
        ).pack(
            pady=(100, 20)
        )

        ctk.CTkLabel(
            left,
            text="Blood Donation\nSystem",
            font=("Arial", 35, "bold"),
            text_color="white"
        ).pack()

        ctk.CTkLabel(
            left,
            text="Become a Donor.\nSave Lives.",
            font=("Arial", 22),
            text_color="white"
        ).pack(
            pady=35
        )
                # ================= RIGHT PANEL =================

        right = ctk.CTkFrame(
            self,
            fg_color="white",
            corner_radius=0
        )

        right.pack(
            side="right",
            fill="both",
            expand=True
        )

        container = ctk.CTkFrame(
            right,
            fg_color="white"
        )

        container.place(
            relx=0.5,
            rely=0.5,
            anchor="center"
        )

        # ================= TITLE =================

        ctk.CTkLabel(
            container,
            text="Create Account",
            font=("Arial", 38, "bold"),
            text_color="#c8102e"
        ).pack(
            pady=(0, 10)
        )

        ctk.CTkLabel(
            container,
            text="Register as a Blood Donor",
            font=("Arial", 20),
            text_color="gray"
        ).pack(
            pady=(0, 30)
        )

        # ================= NAME =================

        self.name = ctk.CTkEntry(
            container,
            width=450,
            height=45,
            placeholder_text="Full Name"
        )

        self.name.pack(pady=8)

        # ================= EMAIL =================

        self.email = ctk.CTkEntry(
            container,
            width=450,
            height=45,
            placeholder_text="Email Address"
        )

        self.email.pack(pady=8)

        # ================= PHONE =================

        self.phone = ctk.CTkEntry(
            container,
            width=450,
            height=45,
            placeholder_text="Phone Number"
        )

        self.phone.pack(pady=8)
                # ================= BLOOD GROUP =================

        self.blood = ctk.CTkComboBox(
            container,
            width=450,
            height=45,
            values=[
                "A+",
                "A-",
                "B+",
                "B-",
                "AB+",
                "AB-",
                "O+",
                "O-"
            ]
        )

        self.blood.set("Select Blood Group")

        self.blood.pack(pady=8)

        # ================= PASSWORD =================

        self.password = ctk.CTkEntry(
            container,
            width=450,
            height=45,
            placeholder_text="Password",
            show="*"
        )

        self.password.pack(pady=8)

        # ================= CONFIRM PASSWORD =================

        self.confirm_password = ctk.CTkEntry(
            container,
            width=450,
            height=45,
            placeholder_text="Confirm Password",
            show="*"
        )

        self.confirm_password.pack(pady=8)
                # ================= REGISTER BUTTON =================

        ctk.CTkButton(
            container,
            text="REGISTER",
            width=450,
            height=45,
            fg_color="#c8102e",
            hover_color="#9b0d22",
            command=self.register
        ).pack(pady=(20, 15))

        # ================= LOGIN LINK =================

        login_label = ctk.CTkLabel(
            container,
            text="Already have an account? Login",
            font=("Arial", 16, "bold"),
            text_color="#c8102e"
        )

        login_label.pack(pady=10)

        login_label.configure(
            cursor="hand2"
        )

        login_label.bind(
            "<Button-1>",
            self.open_login
        )
            # ================= REGISTER =================

    def register(self):

        name = self.name.get().strip()
        email = self.email.get().strip()
        phone = self.phone.get().strip()
        blood = self.blood.get()
        password = self.password.get().strip()
        confirm_password = self.confirm_password.get().strip()

        # Empty field validation
        if not name or not email or not phone or not password:
            messagebox.showerror(
                "Error",
                "Please fill all fields."
            )
            return

        # Blood group validation
        if blood == "Select Blood Group":
            messagebox.showerror(
                "Error",
                "Please select a blood group."
            )
            return

        # Password validation
        if password != confirm_password:
            messagebox.showerror(
                "Error",
                "Passwords do not match."
            )
            return

        try:

            success, message = self.db.register_user(
                name,
                email,
                phone,
                blood,
                password
            )

            if success:

                messagebox.showinfo(
                    "Success",
                    "Registration Successful."
                )

                self.open_login()

            else:

                messagebox.showerror(
                    "Registration Failed",
                    message
                )

        except Exception as e:

            messagebox.showerror(
                "Database Error",
                str(e)
            )

    # ================= OPEN LOGIN =================

    def open_login(self, event=None):

        self.destroy()

        from pages.login import LoginWindow

        app = LoginWindow()
        app.mainloop()


# ================= MAIN =================

if __name__ == "__main__":

    app = RegisterWindow()
    app.mainloop()