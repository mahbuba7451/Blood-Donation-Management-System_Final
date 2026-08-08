import customtkinter as ctk
from tkinter import ttk, messagebox
from datetime import date
from database.database import Database

BLOOD_GROUPS = ["A+", "A-", "B+", "B-", "AB+", "AB-", "O+", "O-"]
STATUSES = ["Pending", "Matched", "Completed"]


class RequestWindow(ctk.CTk):
    def __init__(self):
        super().__init__()
        self.db = Database()
        self.selected_id = None
        self.title("Blood Donation System - Blood Request Management")
        self.state("zoomed")
        self.configure(fg_color="white")

        ctk.CTkLabel(self, text="Blood Request Management", font=("Arial", 34, "bold"),
                     text_color="#c8102e").pack(pady=(20, 10))
        ctk.CTkLabel(self, text="Create, view, update and manage blood requests",
                     font=("Arial", 16), text_color="gray").pack(pady=(0, 10))

        form = ctk.CTkFrame(self, fg_color="white")
        form.pack(pady=8)
        self.patient = ctk.CTkEntry(form, width=250, placeholder_text="Patient Name")
        self.patient.grid(row=0, column=0, padx=10, pady=8)
        self.phone = ctk.CTkEntry(form, width=250, placeholder_text="Phone Number")
        self.phone.grid(row=0, column=1, padx=10, pady=8)
        self.blood = ctk.CTkComboBox(form, width=220, values=BLOOD_GROUPS)
        self.blood.set("Select Blood Group")
        self.blood.grid(row=0, column=2, padx=10, pady=8)
        self.hospital = ctk.CTkEntry(form, width=250, placeholder_text="Hospital")
        self.hospital.grid(row=1, column=0, padx=10, pady=8)
        self.quantity = ctk.CTkEntry(form, width=250, placeholder_text="Quantity (bags)")
        self.quantity.grid(row=1, column=1, padx=10, pady=8)
        self.request_date = ctk.CTkEntry(form, width=220, placeholder_text="YYYY-MM-DD")
        self.request_date.insert(0, date.today().isoformat())
        self.request_date.grid(row=1, column=2, padx=10, pady=8)
        self.status = ctk.CTkComboBox(form, width=250, values=STATUSES)
        self.status.set("Pending")
        self.status.grid(row=2, column=0, padx=10, pady=8)

        self.search = ctk.CTkEntry(self, width=460, placeholder_text="Search Patient / Blood Group / Hospital / Status")
        self.search.pack(pady=12)

        buttons = ctk.CTkFrame(self, fg_color="white")
        buttons.pack(pady=5)
        defs = [
            ("Add", "#c8102e", "#a50d25", self.add_request),
            ("Update", "#1565C0", "#0D47A1", self.update_request),
            ("Delete", "#D32F2F", "#B71C1C", self.delete_request),
            ("Search", "#2E7D32", "#1B5E20", self.search_request),
            ("Refresh", "#1976D2", "#0D47A1", self.load_data),
            ("Back", "gray", "#555555", self.go_back),
        ]
        for i, (text, fg, hover, cmd) in enumerate(defs):
            ctk.CTkButton(buttons, text=text, width=125, height=38, fg_color=fg,
                          hover_color=hover, command=cmd).grid(row=0, column=i, padx=7)

        frame = ctk.CTkFrame(self, fg_color="white")
        frame.pack(fill="both", expand=True, padx=25, pady=15)
        columns = ("ID", "Patient", "Phone", "Blood Group", "Hospital", "Qty", "Date", "Status")
        self.table = ttk.Treeview(frame, columns=columns, show="headings")
        for col in columns:
            self.table.heading(col, text=col)
            self.table.column(col, anchor="center", width=130)
        self.table.column("Patient", width=180)
        self.table.column("Hospital", width=220)
        scroll = ttk.Scrollbar(frame, orient="vertical", command=self.table.yview)
        self.table.configure(yscrollcommand=scroll.set)
        self.table.pack(side="left", fill="both", expand=True)
        scroll.pack(side="right", fill="y")
        self.table.bind("<<TreeviewSelect>>", self.select_data)
        self.protocol("WM_DELETE_WINDOW", self.on_close)
        self.load_data()

    def values(self):
        patient = self.patient.get().strip(); phone = self.phone.get().strip()
        blood = self.blood.get(); hospital = self.hospital.get().strip()
        qty = self.quantity.get().strip(); req_date = self.request_date.get().strip(); status = self.status.get()
        if not all([patient, phone, hospital, qty, req_date]) or blood == "Select Blood Group":
            raise ValueError("Please fill all fields and select a blood group.")
        if not phone.isdigit(): raise ValueError("Phone number must contain only digits.")
        try: qty = int(qty)
        except ValueError: raise ValueError("Quantity must be a whole number.")
        if qty <= 0: raise ValueError("Quantity must be greater than 0.")
        try: date.fromisoformat(req_date)
        except ValueError: raise ValueError("Date must use YYYY-MM-DD format.")
        return patient, phone, blood, hospital, qty, req_date, status

    def add_request(self):
        try:
            ok, msg = self.db.add_request(*self.values())
            (messagebox.showinfo if ok else messagebox.showerror)("Success" if ok else "Error", msg)
            if ok: self.clear_fields(); self.load_data()
        except ValueError as e: messagebox.showerror("Error", str(e))

    def update_request(self):
        if self.selected_id is None:
            return messagebox.showwarning("Warning", "Please select a request first.")
        try:
            ok, msg = self.db.update_request(self.selected_id, *self.values())
            messagebox.showinfo("Success", msg); self.clear_fields(); self.load_data()
        except ValueError as e: messagebox.showerror("Error", str(e))

    def delete_request(self):
        if self.selected_id is None:
            return messagebox.showwarning("Warning", "Please select a request first.")
        if messagebox.askyesno("Confirm Delete", "Are you sure you want to delete this request?"):
            ok, msg = self.db.delete_request(self.selected_id)
            (messagebox.showinfo if ok else messagebox.showerror)("Success" if ok else "Cannot Delete", msg)
            if ok: self.clear_fields(); self.load_data()

    def search_request(self): self.show_rows(self.db.search_request(self.search.get().strip()) if self.search.get().strip() else self.db.get_all_requests())
    def load_data(self): self.show_rows(self.db.get_all_requests())
    def show_rows(self, rows):
        for item in self.table.get_children(): self.table.delete(item)
        for row in rows: self.table.insert("", "end", values=row)

    def select_data(self, event=None):
        selected = self.table.focus()
        if not selected: return
        v = self.table.item(selected, "values")
        if not v: return
        self.selected_id = int(v[0])
        fields = [self.patient, self.phone, self.hospital, self.quantity, self.request_date]
        values = [v[1], v[2], v[4], v[5], v[6]]
        for field, value in zip(fields, values): field.delete(0, "end"); field.insert(0, value)
        self.blood.set(v[3]); self.status.set(v[7])

    def clear_fields(self):
        for e in [self.patient, self.phone, self.hospital, self.quantity, self.request_date]: e.delete(0, "end")
        self.request_date.insert(0, date.today().isoformat()); self.blood.set("Select Blood Group"); self.status.set("Pending"); self.selected_id = None
    def go_back(self): self.db.close(); self.destroy(); from pages.dashboard import Dashboard; Dashboard().mainloop()
    def on_close(self): self.db.close(); self.destroy()


if __name__ == "__main__": RequestWindow().mainloop()
