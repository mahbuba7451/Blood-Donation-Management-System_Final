import customtkinter as ctk
from tkinter import messagebox

from utils.validators import validate_login
from pages.register import RegisterWindow
from database.database import Database


class LoginWindow(ctk.CTk):

    def __init__(self):
        super().__init__()

        self.title("Blood Donation System - Login")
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
            pady=(120, 20)
        )

        ctk.CTkLabel(
            left,
            text="Blood Donation\nSystem",
            font=("Arial", 35, "bold"),
            text_color="white"
        ).pack()

        ctk.CTkLabel(
            left,
            text="Donate Blood.\nSave Lives.",
            font=("Arial", 22),
            text_color="white"
        ).pack(pady=35)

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

        ctk.CTkLabel(
            container,
            text="Welcome Back!",
            font=("Arial", 38, "bold"),
            text_color="#c8102e"
        ).pack(pady=(0, 10))

        ctk.CTkLabel(
            container,
            text="Login to Continue",
            font=("Arial", 20),
            text_color="gray"
        ).pack(pady=(0, 40))

        # ================= EMAIL =================

        self.email = ctk.CTkEntry(
            container,
            width=450,
            height=45,
            placeholder_text="Enter Email"
        )

        self.email.pack(pady=10)

        # ================= PASSWORD =================

        self.password = ctk.CTkEntry(
            container,
            width=450,
            height=45,
            placeholder_text="Enter Password",
            show="*"
        )

        self.password.pack(pady=10)

        # ================= LOGIN BUTTON =================

        ctk.CTkButton(
            container,
            text="LOGIN",
            width=450,
            height=45,
            fg_color="#c8102e",
            hover_color="#9b0d22",
            command=self.login
        ).pack(pady=25)

        # ================= REGISTER =================

        register = ctk.CTkLabel(
            container,
            text="Don't have an account? Register",
            font=("Arial", 16, "bold"),
            text_color="#c8102e"
        )

        register.pack(pady=20)

        register.configure(
            cursor="hand2"
        )

        register.bind(
            "<Button-1>",
            self.open_register
        )
            # ================= LOGIN =================

    def login(self):

        email = self.email.get().strip()
        password = self.password.get().strip()

        # Empty field check
        if not email or not password:
            messagebox.showerror(
                "Error",
                "Please enter email and password."
            )
            return

        # Validate input
        valid, message = validate_login(
            email,
            password
        )

        if not valid:
            messagebox.showerror(
                "Error",
                message
            )
            return

        try:

            db = Database()

            success, user = db.login_user(
                email,
                password
            )

            if success:

                messagebox.showinfo(
                    "Success",
                    "Login Successful!"
                )

                db.close()

                self.destroy()

                from pages.dashboard import Dashboard

                app = Dashboard()
                app.mainloop()

            else:

                db.close()

                messagebox.showerror(
                    "Login Failed",
                    "Invalid Email or Password."
                )

        except Exception as e:

            messagebox.showerror(
                "Database Error",
                str(e)
            )

    # ================= OPEN REGISTER =================

    def open_register(self, event=None):

        self.destroy()

        app = RegisterWindow()
        app.mainloop()


# ================= MAIN =================

if __name__ == "__main__":

    app = LoginWindow()
    app.mainloop()