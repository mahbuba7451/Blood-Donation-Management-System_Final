import customtkinter as ctk
from pages.login import LoginWindow


class SplashScreen(ctk.CTk):

    def __init__(self):
        super().__init__()

        self.title("Blood Donation System")
        self.state("zoomed")
        self.configure(fg_color="#c8102e")

        self.after(100, self.build_ui)

    def build_ui(self):

        container = ctk.CTkFrame(
            self,
            fg_color="transparent"
        )
        container.place(relx=0.5, rely=0.5, anchor="center")

        blood = ctk.CTkLabel(
            container,
            text="🩸",
            font=("Arial", 120)
        )
        blood.pack(pady=20)

        title = ctk.CTkLabel(
            container,
            text="Blood Donation System",
            font=("Arial", 42, "bold"),
            text_color="white"
        )
        title.pack()

        subtitle = ctk.CTkLabel(
            container,
            text="Donate Blood • Save Lives",
            font=("Arial", 22),
            text_color="white"
        )
        subtitle.pack(pady=15)

        btn = ctk.CTkButton(
            container,
            text="Get Started",
            width=220,
            height=50,
            fg_color="white",
            text_color="#c8102e",
            hover_color="#efefef",
            command=self.open_login
        )
        btn.pack(pady=35)

    def open_login(self):

        self.destroy()

        login = LoginWindow()
        login.mainloop()