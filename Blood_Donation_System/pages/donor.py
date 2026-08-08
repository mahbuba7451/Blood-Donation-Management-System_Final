import customtkinter as ctk
from tkinter import ttk
from tkinter import messagebox

from database.database import Database


class DonorWindow(ctk.CTk):

    def __init__(self):
        super().__init__()

        self.db = Database()

        self.title("Blood Donation System - Donor Management")
        self.state("zoomed")
        self.configure(fg_color="white")

        self.selected_id = None

        # ================= TITLE =================

        ctk.CTkLabel(
            self,
            text="Donor Management",
            font=("Arial", 34, "bold"),
            text_color="#c8102e"
        ).pack(pady=20)

        # ================= FORM =================

        form = ctk.CTkFrame(
            self,
            fg_color="white"
        )
        form.pack(pady=10)

        self.name = ctk.CTkEntry(
            form,
            width=280,
            placeholder_text="Full Name"
        )
        self.name.grid(row=0, column=0, padx=15, pady=10)

        self.email = ctk.CTkEntry(
            form,
            width=280,
            placeholder_text="Email"
        )
        self.email.grid(row=0, column=1, padx=15, pady=10)

        self.phone = ctk.CTkEntry(
            form,
            width=280,
            placeholder_text="Phone Number"
        )
        self.phone.grid(row=1, column=0, padx=15, pady=10)

        self.blood = ctk.CTkComboBox(
            form,
            width=280,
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
        self.blood.grid(row=1, column=1, padx=15, pady=10)

        self.password = ctk.CTkEntry(
            form,
            width=280,
            placeholder_text="Password",
            show="*"
        )
        self.password.grid(row=2, column=0, padx=15, pady=10)

        # ================= SEARCH =================

        self.search = ctk.CTkEntry(
            self,
            width=450,
            placeholder_text="Search Donor"
        )
        self.search.pack(pady=15)
                # ================= BUTTONS =================

        button_frame = ctk.CTkFrame(
            self,
            fg_color="white"
        )
        button_frame.pack(pady=10)

        # Add Button
        ctk.CTkButton(
            button_frame,
            text="Add",
            width=130,
            height=40,
            fg_color="#c8102e",
            hover_color="#a50d25",
            command=self.add_donor
        ).grid(row=0, column=0, padx=10)

        # Update Button
        ctk.CTkButton(
            button_frame,
            text="Update",
            width=130,
            height=40,
            fg_color="#1565C0",
            hover_color="#0D47A1",
            command=self.update_donor
        ).grid(row=0, column=1, padx=10)

        # Delete Button
        ctk.CTkButton(
            button_frame,
            text="Delete",
            width=130,
            height=40,
            fg_color="#D32F2F",
            hover_color="#B71C1C",
            command=self.delete_donor
        ).grid(row=0, column=2, padx=10)

        # Search Button
        ctk.CTkButton(
            button_frame,
            text="Search",
            width=130,
            height=40,
            fg_color="#2E7D32",
            hover_color="#1B5E20",
            command=self.search_donor
        ).grid(row=0, column=3, padx=10)

        # Refresh Button
        ctk.CTkButton(
            button_frame,
            text="Refresh",
            width=130,
            height=40,
            fg_color="#1976D2",
            hover_color="#0D47A1",
            command=self.load_data
        ).grid(row=0, column=4, padx=10)

        # Back Button
        ctk.CTkButton(
            button_frame,
            text="Back",
            width=130,
            height=40,
            fg_color="gray",
            hover_color="#555555",
            command=self.go_back
        ).grid(row=0, column=5, padx=10)
                # ================= DONOR TABLE =================

        table_frame = ctk.CTkFrame(
            self,
            fg_color="white"
        )
        table_frame.pack(
            fill="both",
            expand=True,
            padx=25,
            pady=20
        )

        columns = (
            "ID",
            "Name",
            "Email",
            "Phone",
            "Blood Group"
        )

        self.table = ttk.Treeview(
            table_frame,
            columns=columns,
            show="headings"
        )

        # Table Headings
        for col in columns:
            self.table.heading(
                col,
                text=col
            )

        # Column Width
        self.table.column(
            "ID",
            width=80,
            anchor="center"
        )

        self.table.column(
            "Name",
            width=220,
            anchor="center"
        )

        self.table.column(
            "Email",
            width=250,
            anchor="center"
        )

        self.table.column(
            "Phone",
            width=180,
            anchor="center"
        )

        self.table.column(
            "Blood Group",
            width=150,
            anchor="center"
        )

        # Scrollbar
        scrollbar = ttk.Scrollbar(
            table_frame,
            orient="vertical",
            command=self.table.yview
        )

        self.table.configure(
            yscrollcommand=scrollbar.set
        )

        self.table.pack(
            side="left",
            fill="both",
            expand=True
        )

        scrollbar.pack(
            side="right",
            fill="y"
        )

        # Select Row
        self.table.bind(
            "<<TreeviewSelect>>",
            self.select_data
        )

        # Load Existing Donors
        self.load_data()
            # ================= LOAD DATA =================

    def load_data(self):

        # Clear old data
        for item in self.table.get_children():
            self.table.delete(item)

        # Get donors from database
        donors = self.db.get_all_users()

        # Insert donors into table
        for donor in donors:

            self.table.insert(
                "",
                "end",
                values=(
                    donor[0],
                    donor[1],
                    donor[2],
                    donor[3],
                    donor[4]
                )
            )

    # ================= SELECT DONOR =================

    def select_data(self, event=None):

        selected = self.table.focus()

        if not selected:
            return

        values = self.table.item(
            selected,
            "values"
        )

        if not values:
            return

        self.selected_id = values[0]

        # Name
        self.name.delete(0, "end")
        self.name.insert(0, values[1])

        # Email
        self.email.delete(0, "end")
        self.email.insert(0, values[2])

        # Phone
        self.phone.delete(0, "end")
        self.phone.insert(0, values[3])

        # Blood Group
        self.blood.set(values[4])

        # Password
        self.password.delete(0, "end")
            # ================= ADD DONOR =================

    def add_donor(self):

        name = self.name.get().strip()
        email = self.email.get().strip()
        phone = self.phone.get().strip()
        blood = self.blood.get()
        password = self.password.get().strip()

        # Check empty fields
        if not name:
            messagebox.showerror(
                "Error",
                "Please enter donor name."
            )
            return

        if not email:
            messagebox.showerror(
                "Error",
                "Please enter email."
            )
            return

        if not phone:
            messagebox.showerror(
                "Error",
                "Please enter phone number."
            )
            return

        if blood == "Select Blood Group":
            messagebox.showerror(
                "Error",
                "Please select blood group."
            )
            return

        if not password:
            messagebox.showerror(
                "Error",
                "Please enter password."
            )
            return

        # Add donor to database
        success, message = self.db.add_donor(
            name,
            email,
            phone,
            blood,
            password
        )

        if success:

            messagebox.showinfo(
                "Success",
                "Donor Added Successfully."
            )

            self.clear_fields()
            self.load_data()

        else:

            messagebox.showerror(
                "Registration Failed",
                message
            )
                # ================= UPDATE DONOR =================

    def update_donor(self):

        if self.selected_id is None:
            messagebox.showwarning(
                "Warning",
                "Please select a donor from the table first."
            )
            return

        name = self.name.get().strip()
        email = self.email.get().strip()
        phone = self.phone.get().strip()
        blood = self.blood.get()
        password = self.password.get().strip()

        if not name or not email or not phone:
            messagebox.showerror(
                "Error",
                "Please fill name, email and phone. Leave password blank to keep the current password."
            )
            return

        if blood == "Select Blood Group":
            messagebox.showerror(
                "Error",
                "Please select blood group."
            )
            return

        try:

            success, message = self.db.update_donor(
                self.selected_id,
                name,
                email,
                phone,
                blood,
                password
            )

            if not success:
                messagebox.showerror("Update Failed", message)
                return

            messagebox.showinfo(
                "Success",
                message
            )

            self.clear_fields()
            self.load_data()

        except Exception as e:

            messagebox.showerror(
                "Error",
                str(e)
            )

    # ================= DELETE DONOR =================

    def delete_donor(self):

        if self.selected_id is None:
            messagebox.showwarning(
                "Warning",
                "Please select a donor from the table first."
            )
            return

        confirm = messagebox.askyesno(
            "Confirm Delete",
            "Are you sure you want to delete this donor?"
        )

        if not confirm:
            return

        try:

            self.db.delete_donor(
                self.selected_id
            )

            messagebox.showinfo(
                "Success",
                "Donor Deleted Successfully."
            )

            self.clear_fields()
            self.load_data()

        except Exception as e:

            messagebox.showerror(
                "Error",
                str(e)
            )
                # ================= SEARCH DONOR =================

    def search_donor(self):

        keyword = self.search.get().strip()

        # If search box is empty, show all donors
        if keyword == "":
            self.load_data()
            return

        # Clear table
        for item in self.table.get_children():
            self.table.delete(item)

        # Search database
        donors = self.db.search_donor(keyword)

        if not donors:
            messagebox.showinfo(
                "Search Result",
                "No donor found."
            )
            return

        # Show search results
        for donor in donors:

            self.table.insert(
                "",
                "end",
                values=(
                    donor[0],
                    donor[1],
                    donor[2],
                    donor[3],
                    donor[4]
                )
            )

    # ================= CLEAR FIELDS =================

    def clear_fields(self):

        self.name.delete(0, "end")
        self.email.delete(0, "end")
        self.phone.delete(0, "end")
        self.password.delete(0, "end")

        self.blood.set(
            "Select Blood Group"
        )

        self.selected_id = None

        self.table.selection_remove(
            self.table.selection()
        )
            # ================= GO BACK =================

    def go_back(self):

        self.destroy()

        from pages.dashboard import Dashboard

        app = Dashboard()
        app.mainloop()

    # ================= CLOSE WINDOW =================

    def on_close(self):

        try:
            self.db.close()
        except Exception:
            pass

        self.destroy()


# ================= MAIN =================

if __name__ == "__main__":

    app = DonorWindow()

    app.protocol(
        "WM_DELETE_WINDOW",
        app.on_close
    )

    app.mainloop()