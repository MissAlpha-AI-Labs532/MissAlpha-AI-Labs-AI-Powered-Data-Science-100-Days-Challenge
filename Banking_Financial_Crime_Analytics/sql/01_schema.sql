PRAGMA foreign_keys=ON;
CREATE TABLE customers(customer_id TEXT PRIMARY KEY, customer_segment TEXT, account_age_years INTEGER, home_city TEXT);
CREATE TABLE transactions(transaction_id TEXT PRIMARY KEY, customer_id TEXT NOT NULL, transaction_ts TEXT NOT NULL, amount_inr REAL NOT NULL, location TEXT, transaction_type TEXT, channel TEXT, FOREIGN KEY(customer_id) REFERENCES customers(customer_id));
