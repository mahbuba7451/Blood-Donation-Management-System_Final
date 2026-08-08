import customtkinter as ctk
from database.database import Database


class Dashboard(ctk.CTk):
    def __init__(self):
        super().__init__()
        self.title("Blood Donation System - Dashboard")
        self.state("zoomed")
        self.configure(fg_color="white")

        left = ctk.CTkFrame(self, width=320, fg_color="#c8102e", corner_radius=0)
        left.pack(side="left", fill="y"); left.pack_propagate(False)
        ctk.CTkLabel(left, text="🩸", font=("Arial", 70)).pack(pady=(65, 10))
        ctk.CTkLabel(left, text="Blood Donation\nSystem", font=("Arial", 28, "bold"), text_color="white").pack()
        ctk.CTkLabel(left, text="Dashboard", font=("Arial", 22), text_color="white").pack(pady=(15, 35))

        for text, command in [
            ("👤 Donor Management", self.open_donor),
            ("🩸 Blood Requests", self.open_request),
            ("❤️ Donations", self.open_donation),
        ]:
            ctk.CTkButton(left, text=text, width=240, height=45, fg_color="white",
                          text_color="#c8102e", hover_color="#eeeeee", command=command).pack(pady=10)
        ctk.CTkButton(left, text="🚪 Logout", width=240, height=45, fg_color="black",
                      hover_color="gray", command=self.logout).pack(pady=55)

        right = ctk.CTkFrame(self, fg_color="white", corner_radius=0)
        right.pack(side="right", fill="both", expand=True)
        ctk.CTkLabel(right, text="Welcome To Blood Donation Management System",
                     font=("Arial", 34, "bold"), text_color="#c8102e").pack(pady=(95, 12))
        ctk.CTkLabel(right, text="Manage Donors, Blood Requests and Donations Easily",
                     font=("Arial", 20), text_color="gray").pack()

        db = Database(); donors, requests, donations = db.dashboard_counts(); db.close()
        stats = ctk.CTkFrame(right, fg_color="white"); stats.pack(pady=55)
        for i, (number, label) in enumerate([(donors, "Registered Donors"), (requests, "Blood Requests"), (donations, "Donations")]):
            card = ctk.CTkFrame(stats, width=230, height=145, fg_color="#fff5f6", border_width=1,
                                border_color="#f2c4cb", corner_radius=15)
            card.grid(row=0, column=i, padx=14); card.grid_propagate(False)
            ctk.CTkLabel(card, text=str(number), font=("Arial", 38, "bold"), text_color="#c8102e").place(relx=.5, rely=.38, anchor="center")
            ctk.CTkLabel(card, text=label, font=("Arial", 16), text_color="#555555").place(relx=.5, rely=.68, anchor="center")

        ctk.CTkLabel(right, text="Donations is the link entity connecting a Donor with a Blood Request.",
                     font=("Arial", 16), text_color="#666666").pack(pady=15)

    def open_donor(self):
        self.destroy(); from pages.donor import DonorWindow; DonorWindow().mainloop()
    def open_request(self):
        self.destroy(); from pages.request import RequestWindow; RequestWindow().mainloop()
    def open_donation(self):
        self.destroy(); from pages.donation import DonationWindow; DonationWindow().mainloop()
    def logout(self):
        self.destroy(); from pages.login import LoginWindow; LoginWindow().mainloop()


if __name__ == "__main__": Dashboard().mainloop()
