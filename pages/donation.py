import customtkinter as ctk
from tkinter import ttk, messagebox
from datetime import date
from database.database import Database


class DonationWindow(ctk.CTk):
    """CRUD screen for Donations, the link entity between Donor and Blood Request."""
    def __init__(self):
        super().__init__()
        self.db = Database(); self.selected_id = None
        self.donor_map = {}; self.request_map = {}
        self.title("Blood Donation System - Donation Management")
        self.state("zoomed"); self.configure(fg_color="white")

        ctk.CTkLabel(self, text="Donation Management", font=("Arial", 34, "bold"), text_color="#c8102e").pack(pady=(20, 8))
        ctk.CTkLabel(self, text="Link donors with blood requests and manage donation records",
                     font=("Arial", 16), text_color="gray").pack(pady=(0, 12))

        form = ctk.CTkFrame(self, fg_color="white"); form.pack(pady=8)
        self.donor = ctk.CTkComboBox(form, width=340, values=["No donors available"])
        self.donor.grid(row=0, column=0, padx=10, pady=8)
        self.request = ctk.CTkComboBox(form, width=400, values=["No requests available"])
        self.request.grid(row=0, column=1, padx=10, pady=8)
        self.donation_date = ctk.CTkEntry(form, width=220, placeholder_text="YYYY-MM-DD")
        self.donation_date.insert(0, date.today().isoformat()); self.donation_date.grid(row=1, column=0, padx=10, pady=8)
        self.quantity = ctk.CTkEntry(form, width=220, placeholder_text="Quantity (bags)")
        self.quantity.grid(row=1, column=1, padx=10, pady=8, sticky="w")
        self.notes = ctk.CTkEntry(form, width=400, placeholder_text="Notes (optional)")
        self.notes.grid(row=2, column=0, columnspan=2, padx=10, pady=8)

        self.search = ctk.CTkEntry(self, width=480, placeholder_text="Search Donor / Patient / Blood Group / Date")
        self.search.pack(pady=12)
        buttons = ctk.CTkFrame(self, fg_color="white"); buttons.pack(pady=5)
        defs = [
            ("Add", "#c8102e", "#a50d25", self.add_donation), ("Update", "#1565C0", "#0D47A1", self.update_donation),
            ("Delete", "#D32F2F", "#B71C1C", self.delete_donation), ("Search", "#2E7D32", "#1B5E20", self.search_donation),
            ("Refresh", "#1976D2", "#0D47A1", self.refresh_all), ("Back", "gray", "#555555", self.go_back)]
        for i, (text, fg, hover, cmd) in enumerate(defs):
            ctk.CTkButton(buttons, text=text, width=125, height=38, fg_color=fg, hover_color=hover, command=cmd).grid(row=0, column=i, padx=7)

        frame = ctk.CTkFrame(self, fg_color="white"); frame.pack(fill="both", expand=True, padx=25, pady=15)
        columns = ("ID", "Donor ID", "Donor", "Request ID", "Patient", "Blood Group", "Date", "Qty", "Notes")
        self.table = ttk.Treeview(frame, columns=columns, show="headings")
        for col in columns:
            self.table.heading(col, text=col); self.table.column(col, anchor="center", width=120)
        self.table.column("Donor", width=180); self.table.column("Patient", width=180); self.table.column("Notes", width=220)
        scroll = ttk.Scrollbar(frame, orient="vertical", command=self.table.yview); self.table.configure(yscrollcommand=scroll.set)
        self.table.pack(side="left", fill="both", expand=True); scroll.pack(side="right", fill="y")
        self.table.bind("<<TreeviewSelect>>", self.select_data); self.protocol("WM_DELETE_WINDOW", self.on_close)
        self.refresh_all()

    def load_choices(self):
        donors = self.db.get_donor_choices(); requests = self.db.get_request_choices()
        self.donor_map = {f"#{r[0]} - {r[1]} ({r[2]})": r[0] for r in donors}
        self.request_map = {f"#{r[0]} - {r[1]} | {r[2]} | {r[3]}": r[0] for r in requests}
        donor_vals = list(self.donor_map) or ["No donors available"]
        req_vals = list(self.request_map) or ["No requests available"]
        self.donor.configure(values=donor_vals); self.request.configure(values=req_vals)
        self.donor.set(donor_vals[0]); self.request.set(req_vals[0])

    def values(self):
        donor_label = self.donor.get(); req_label = self.request.get()
        if donor_label not in self.donor_map: raise ValueError("Please add/select a donor first.")
        if req_label not in self.request_map: raise ValueError("Please add/select a blood request first.")
        d = self.donation_date.get().strip(); q = self.quantity.get().strip(); notes = self.notes.get().strip()
        try: date.fromisoformat(d)
        except ValueError: raise ValueError("Date must use YYYY-MM-DD format.")
        try: q = int(q)
        except ValueError: raise ValueError("Quantity must be a whole number.")
        if q <= 0: raise ValueError("Quantity must be greater than 0.")
        return self.donor_map[donor_label], self.request_map[req_label], d, q, notes

    def add_donation(self):
        try:
            ok, msg = self.db.add_donation(*self.values()); (messagebox.showinfo if ok else messagebox.showerror)("Success" if ok else "Error", msg)
            if ok: self.clear_fields(); self.refresh_all()
        except ValueError as e: messagebox.showerror("Error", str(e))

    def update_donation(self):
        if self.selected_id is None: return messagebox.showwarning("Warning", "Please select a donation first.")
        try:
            ok, msg = self.db.update_donation(self.selected_id, *self.values()); messagebox.showinfo("Success", msg); self.clear_fields(); self.refresh_all()
        except ValueError as e: messagebox.showerror("Error", str(e))

    def delete_donation(self):
        if self.selected_id is None: return messagebox.showwarning("Warning", "Please select a donation first.")
        if messagebox.askyesno("Confirm Delete", "Are you sure you want to delete this donation?"):
            ok, msg = self.db.delete_donation(self.selected_id); messagebox.showinfo("Success", msg); self.clear_fields(); self.refresh_all()

    def show_rows(self, rows):
        for item in self.table.get_children(): self.table.delete(item)
        for row in rows: self.table.insert("", "end", values=row)
    def load_data(self): self.show_rows(self.db.get_all_donations())
    def search_donation(self): self.show_rows(self.db.search_donation(self.search.get().strip()) if self.search.get().strip() else self.db.get_all_donations())
    def refresh_all(self): self.load_choices(); self.load_data()

    def select_data(self, event=None):
        selected = self.table.focus(); v = self.table.item(selected, "values") if selected else None
        if not v: return
        self.selected_id = int(v[0]); donor_id = int(v[1]); request_id = int(v[3])
        for label, ident in self.donor_map.items():
            if ident == donor_id: self.donor.set(label); break
        for label, ident in self.request_map.items():
            if ident == request_id: self.request.set(label); break
        self.donation_date.delete(0, "end"); self.donation_date.insert(0, v[6])
        self.quantity.delete(0, "end"); self.quantity.insert(0, v[7])
        self.notes.delete(0, "end"); self.notes.insert(0, v[8])

    def clear_fields(self):
        self.donation_date.delete(0, "end"); self.donation_date.insert(0, date.today().isoformat())
        self.quantity.delete(0, "end"); self.notes.delete(0, "end"); self.selected_id = None
    def go_back(self): self.db.close(); self.destroy(); from pages.dashboard import Dashboard; Dashboard().mainloop()
    def on_close(self): self.db.close(); self.destroy()


if __name__ == "__main__": DonationWindow().mainloop()
