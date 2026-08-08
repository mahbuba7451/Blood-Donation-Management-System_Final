import os
import sqlite3
from pathlib import Path


class Database:
    """SQLite data-access layer for the Blood Donation Management System."""

    def __init__(self, db_path=None):
        project_root = Path(__file__).resolve().parent.parent
        self.db_path = Path(db_path) if db_path else project_root / "database" / "blood.db"
        self.db_path.parent.mkdir(parents=True, exist_ok=True)
        self.connection = sqlite3.connect(str(self.db_path))
        self.connection.execute("PRAGMA foreign_keys = ON")
        self.cursor = self.connection.cursor()
        self.create_tables()

    def create_tables(self):
        # Entity 1: donors
        self.cursor.execute("""
            CREATE TABLE IF NOT EXISTS donors (
                donor_id INTEGER PRIMARY KEY AUTOINCREMENT,
                full_name TEXT NOT NULL,
                email TEXT NOT NULL UNIQUE,
                phone TEXT NOT NULL UNIQUE,
                blood_group TEXT NOT NULL,
                password TEXT NOT NULL
            )
        """)

        # Migrate legacy 'users' data, if present, without deleting it.
        legacy = self.cursor.execute(
            "SELECT name FROM sqlite_master WHERE type='table' AND name='users'"
        ).fetchone()
        if legacy:
            try:
                rows = self.cursor.execute(
                    "SELECT name, email, phone, blood_group, password FROM users"
                ).fetchall()
                for row in rows:
                    self.cursor.execute("""
                        INSERT OR IGNORE INTO donors
                            (full_name, email, phone, blood_group, password)
                        VALUES (?, ?, ?, ?, ?)
                    """, row)
            except sqlite3.Error:
                pass

        # Entity 2: blood_requests
        self.cursor.execute("""
            CREATE TABLE IF NOT EXISTS blood_requests (
                request_id INTEGER PRIMARY KEY AUTOINCREMENT,
                patient_name TEXT NOT NULL,
                phone TEXT NOT NULL,
                blood_group TEXT NOT NULL,
                hospital TEXT NOT NULL,
                quantity INTEGER NOT NULL CHECK (quantity > 0),
                request_date TEXT NOT NULL,
                status TEXT NOT NULL DEFAULT 'Pending'
                    CHECK (status IN ('Pending', 'Matched', 'Completed'))
            )
        """)

        # Migrate legacy requests if they exist.
        old_req = self.cursor.execute(
            "SELECT name FROM sqlite_master WHERE type='table' AND name='requests'"
        ).fetchone()
        if old_req:
            try:
                rows = self.cursor.execute(
                    "SELECT patient_name, phone, blood_group, hospital, quantity FROM requests"
                ).fetchall()
                for row in rows:
                    self.cursor.execute("""
                        INSERT INTO blood_requests
                            (patient_name, phone, blood_group, hospital, quantity, request_date, status)
                        SELECT ?, ?, ?, ?, ?, date('now'), 'Pending'
                        WHERE NOT EXISTS (
                            SELECT 1 FROM blood_requests
                            WHERE patient_name=? AND phone=? AND hospital=? AND quantity=?
                        )
                    """, row + (row[0], row[1], row[3], row[4]))
            except sqlite3.Error:
                pass

        # Entity 3 / Link Entity: donations
        # It connects a Donor to a Blood Request.
        columns = []
        old_don = self.cursor.execute(
            "SELECT name FROM sqlite_master WHERE type='table' AND name='donations'"
        ).fetchone()
        if old_don:
            columns = [r[1] for r in self.cursor.execute("PRAGMA table_info(donations)").fetchall()]

        if old_don and ("donor_id" not in columns or "request_id" not in columns):
            self.cursor.execute("ALTER TABLE donations RENAME TO donations_legacy")

        self.cursor.execute("""
            CREATE TABLE IF NOT EXISTS donations (
                donation_id INTEGER PRIMARY KEY AUTOINCREMENT,
                donor_id INTEGER NOT NULL,
                request_id INTEGER NOT NULL,
                donation_date TEXT NOT NULL,
                quantity INTEGER NOT NULL CHECK (quantity > 0),
                notes TEXT,
                FOREIGN KEY (donor_id) REFERENCES donors(donor_id)
                    ON UPDATE CASCADE ON DELETE RESTRICT,
                FOREIGN KEY (request_id) REFERENCES blood_requests(request_id)
                    ON UPDATE CASCADE ON DELETE RESTRICT
            )
        """)
        self.connection.commit()

    # ---------------- DONOR CRUD ----------------
    def register_user(self, name, email, phone, blood, password):
        try:
            self.cursor.execute("""
                INSERT INTO donors (full_name, email, phone, blood_group, password)
                VALUES (?, ?, ?, ?, ?)
            """, (name, email, phone, blood, password))
            self.connection.commit()
            return True, "Registration Successful."
        except sqlite3.IntegrityError:
            return False, "Email or Phone Already Exists."

    def login_user(self, email, password):
        self.cursor.execute("""
            SELECT donor_id, full_name, email, phone, blood_group
            FROM donors WHERE email=? AND password=?
        """, (email, password))
        user = self.cursor.fetchone()
        return (True, user) if user else (False, None)

    def get_all_users(self):
        self.cursor.execute("""
            SELECT donor_id, full_name, email, phone, blood_group, password
            FROM donors ORDER BY donor_id DESC
        """)
        return self.cursor.fetchall()

    def get_donor_choices(self):
        self.cursor.execute("SELECT donor_id, full_name, blood_group FROM donors ORDER BY full_name")
        return self.cursor.fetchall()

    def add_donor(self, name, email, phone, blood, password):
        return self.register_user(name, email, phone, blood, password)

    def update_donor(self, donor_id, name, email, phone, blood, password):
        try:
            if password:
                self.cursor.execute("""
                    UPDATE donors SET full_name=?, email=?, phone=?, blood_group=?, password=?
                    WHERE donor_id=?
                """, (name, email, phone, blood, password, donor_id))
            else:
                self.cursor.execute("""
                    UPDATE donors SET full_name=?, email=?, phone=?, blood_group=?
                    WHERE donor_id=?
                """, (name, email, phone, blood, donor_id))
            self.connection.commit()
            return True, "Donor Updated Successfully."
        except sqlite3.IntegrityError:
            return False, "Email or Phone Already Exists."

    def delete_donor(self, donor_id):
        try:
            self.cursor.execute("DELETE FROM donors WHERE donor_id=?", (donor_id,))
            self.connection.commit()
            return True, "Donor Deleted Successfully."
        except sqlite3.IntegrityError:
            return False, "This donor is used in a donation record and cannot be deleted."

    def search_donor(self, keyword):
        k = f"%{keyword}%"
        self.cursor.execute("""
            SELECT donor_id, full_name, email, phone, blood_group, password
            FROM donors
            WHERE full_name LIKE ? OR email LIKE ? OR phone LIKE ? OR blood_group LIKE ?
            ORDER BY donor_id DESC
        """, (k, k, k, k))
        return self.cursor.fetchall()

    # ---------------- BLOOD REQUEST CRUD ----------------
    def add_request(self, patient_name, phone, blood_group, hospital, quantity,
                    request_date, status="Pending"):
        try:
            self.cursor.execute("""
                INSERT INTO blood_requests
                    (patient_name, phone, blood_group, hospital, quantity, request_date, status)
                VALUES (?, ?, ?, ?, ?, ?, ?)
            """, (patient_name, phone, blood_group, hospital, quantity, request_date, status))
            self.connection.commit()
            return True, "Blood Request Added Successfully."
        except sqlite3.Error as e:
            return False, str(e)

    def get_all_requests(self):
        self.cursor.execute("""
            SELECT request_id, patient_name, phone, blood_group, hospital,
                   quantity, request_date, status
            FROM blood_requests ORDER BY request_id DESC
        """)
        return self.cursor.fetchall()

    def get_request_choices(self):
        self.cursor.execute("""
            SELECT request_id, patient_name, blood_group, hospital, status
            FROM blood_requests ORDER BY request_id DESC
        """)
        return self.cursor.fetchall()

    def update_request(self, request_id, patient_name, phone, blood_group, hospital,
                       quantity, request_date, status):
        self.cursor.execute("""
            UPDATE blood_requests
            SET patient_name=?, phone=?, blood_group=?, hospital=?, quantity=?,
                request_date=?, status=?
            WHERE request_id=?
        """, (patient_name, phone, blood_group, hospital, quantity,
              request_date, status, request_id))
        self.connection.commit()
        return True, "Blood Request Updated Successfully."

    def delete_request(self, request_id):
        try:
            self.cursor.execute("DELETE FROM blood_requests WHERE request_id=?", (request_id,))
            self.connection.commit()
            return True, "Blood Request Deleted Successfully."
        except sqlite3.IntegrityError:
            return False, "This request is used in a donation record and cannot be deleted."

    def search_request(self, keyword):
        k = f"%{keyword}%"
        self.cursor.execute("""
            SELECT request_id, patient_name, phone, blood_group, hospital,
                   quantity, request_date, status
            FROM blood_requests
            WHERE patient_name LIKE ? OR phone LIKE ? OR blood_group LIKE ?
               OR hospital LIKE ? OR status LIKE ? OR request_date LIKE ?
            ORDER BY request_id DESC
        """, (k, k, k, k, k, k))
        return self.cursor.fetchall()

    # ---------------- DONATION CRUD (LINK ENTITY) ----------------
    def add_donation(self, donor_id, request_id, donation_date, quantity, notes=""):
        try:
            self.cursor.execute("""
                INSERT INTO donations (donor_id, request_id, donation_date, quantity, notes)
                VALUES (?, ?, ?, ?, ?)
            """, (donor_id, request_id, donation_date, quantity, notes))
            self.connection.commit()
            return True, "Donation Added Successfully."
        except sqlite3.Error as e:
            return False, str(e)

    def get_all_donations(self):
        self.cursor.execute("""
            SELECT d.donation_id, d.donor_id, dn.full_name, d.request_id,
                   br.patient_name, br.blood_group, d.donation_date,
                   d.quantity, COALESCE(d.notes, '')
            FROM donations d
            JOIN donors dn ON dn.donor_id = d.donor_id
            JOIN blood_requests br ON br.request_id = d.request_id
            ORDER BY d.donation_id DESC
        """)
        return self.cursor.fetchall()

    def update_donation(self, donation_id, donor_id, request_id, donation_date, quantity, notes=""):
        self.cursor.execute("""
            UPDATE donations
            SET donor_id=?, request_id=?, donation_date=?, quantity=?, notes=?
            WHERE donation_id=?
        """, (donor_id, request_id, donation_date, quantity, notes, donation_id))
        self.connection.commit()
        return True, "Donation Updated Successfully."

    def delete_donation(self, donation_id):
        self.cursor.execute("DELETE FROM donations WHERE donation_id=?", (donation_id,))
        self.connection.commit()
        return True, "Donation Deleted Successfully."

    def search_donation(self, keyword):
        k = f"%{keyword}%"
        self.cursor.execute("""
            SELECT d.donation_id, d.donor_id, dn.full_name, d.request_id,
                   br.patient_name, br.blood_group, d.donation_date,
                   d.quantity, COALESCE(d.notes, '')
            FROM donations d
            JOIN donors dn ON dn.donor_id = d.donor_id
            JOIN blood_requests br ON br.request_id = d.request_id
            WHERE dn.full_name LIKE ? OR br.patient_name LIKE ?
               OR br.blood_group LIKE ? OR d.donation_date LIKE ?
               OR COALESCE(d.notes, '') LIKE ?
            ORDER BY d.donation_id DESC
        """, (k, k, k, k, k))
        return self.cursor.fetchall()

    def dashboard_counts(self):
        donors = self.cursor.execute("SELECT COUNT(*) FROM donors").fetchone()[0]
        requests = self.cursor.execute("SELECT COUNT(*) FROM blood_requests").fetchone()[0]
        donations = self.cursor.execute("SELECT COUNT(*) FROM donations").fetchone()[0]
        return donors, requests, donations

    def close(self):
        self.connection.close()


if __name__ == "__main__":
    db = Database()
    print("Database ready:", db.db_path)
    print("Counts:", db.dashboard_counts())
    db.close()
