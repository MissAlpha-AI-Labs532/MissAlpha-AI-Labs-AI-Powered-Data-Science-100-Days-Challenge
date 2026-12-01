PRAGMA foreign_keys=ON;
CREATE TABLE suppliers(supplier_id TEXT PRIMARY KEY,supplier_name TEXT,region TEXT,supplier_tier TEXT);
CREATE TABLE orders(order_id TEXT PRIMARY KEY,supplier_id TEXT,sku_id TEXT,order_date TEXT,promised_date TEXT,delivered_date TEXT,quantity INTEGER,unit_cost_inr REAL,FOREIGN KEY(supplier_id) REFERENCES suppliers(supplier_id));
CREATE TABLE inventory(inventory_id TEXT PRIMARY KEY,sku_id TEXT,warehouse TEXT,on_hand_qty INTEGER,reorder_point INTEGER,stockout_flag INTEGER);
