-- Blood Donation Management System
-- Main entities: donors, blood_requests, donations
-- donations is the link entity between donors and blood_requests.

CREATE TABLE donors (
    donor_id INTEGER PRIMARY KEY AUTOINCREMENT,
    full_name TEXT NOT NULL,
    email TEXT NOT NULL UNIQUE,
    phone TEXT NOT NULL UNIQUE,
    blood_group TEXT NOT NULL,
    password TEXT NOT NULL
);

CREATE TABLE blood_requests (
    request_id INTEGER PRIMARY KEY AUTOINCREMENT,
    patient_name TEXT NOT NULL,
    phone TEXT NOT NULL,
    blood_group TEXT NOT NULL,
    hospital TEXT NOT NULL,
    quantity INTEGER NOT NULL CHECK (quantity > 0),
    request_date TEXT NOT NULL,
    status TEXT NOT NULL DEFAULT 'Pending'
        CHECK (status IN ('Pending', 'Matched', 'Completed'))
);

CREATE TABLE donations (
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
);
