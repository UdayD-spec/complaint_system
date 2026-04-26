import sqlite3

conn = sqlite3.connect("database.db")
cursor = conn.cursor()

# =========================
# CREATE TABLES (same logic)
# =========================

# USERS
cursor.execute("""
CREATE TABLE IF NOT EXISTS users(
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    username TEXT UNIQUE NOT NULL,
    email TEXT UNIQUE NOT NULL,
    phone TEXT NOT NULL,
    password TEXT NOT NULL
)
""")

# COMPLAINTS
cursor.execute("""
CREATE TABLE IF NOT EXISTS complaints(
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    complaint_no TEXT UNIQUE,
    user_id INTEGER NOT NULL,
    title TEXT NOT NULL,
    description TEXT NOT NULL,
    department TEXT,
    status TEXT DEFAULT 'Pending',
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    FOREIGN KEY(user_id) REFERENCES users(id)
)
""")

# COMPLAINT HISTORY
cursor.execute("""
CREATE TABLE IF NOT EXISTS complaint_history(
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    complaint_id INTEGER,
    action TEXT,
    old_value TEXT,
    new_value TEXT,
    updated_by TEXT,
    updated_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    FOREIGN KEY(complaint_id) REFERENCES complaints(id)
)
""")

# CONTACT MESSAGES
cursor.execute("""
CREATE TABLE IF NOT EXISTS contact_messages(
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    name TEXT NOT NULL,
    email TEXT NOT NULL,
    subject TEXT NOT NULL,
    message TEXT NOT NULL,
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
)
""")

# DEPARTMENTS
cursor.execute("""
CREATE TABLE IF NOT EXISTS departments(
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    name TEXT UNIQUE NOT NULL
)
""")

# ✅ FEEDBACK TABLE
cursor.execute("""
CREATE TABLE IF NOT EXISTS feedback(
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    user_id INTEGER,
    name TEXT,
    message TEXT NOT NULL,
    rating INTEGER,
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    FOREIGN KEY(user_id) REFERENCES users(id)
)
""")


# =========================
# SAFE COLUMN ADDER (NEW)
# =========================
def column_exists(table_name, col_name):
    cursor.execute(f"PRAGMA table_info({table_name})")
    cols = [r[1] for r in cursor.fetchall()]
    return col_name in cols


# =========================
# SAFE ALTERs (same logic but safer)
# =========================

# complaints.resolved_at
if not column_exists("complaints", "resolved_at"):
    cursor.execute("ALTER TABLE complaints ADD COLUMN resolved_at TIMESTAMP")

# complaints.admin_remark
if not column_exists("complaints", "admin_remark"):
    cursor.execute("ALTER TABLE complaints ADD COLUMN admin_remark TEXT")

# users.is_admin
if not column_exists("users", "is_admin"):
    cursor.execute("ALTER TABLE users ADD COLUMN is_admin INTEGER DEFAULT 0")

# users.is_blocked
if not column_exists("users", "is_blocked"):
    cursor.execute("ALTER TABLE users ADD COLUMN is_blocked INTEGER DEFAULT 0")


# =========================
# OPTIONAL: Helpful Indexes (no logic change)
# =========================
try:
    cursor.execute("CREATE INDEX IF NOT EXISTS idx_complaints_user_id ON complaints(user_id)")
    cursor.execute("CREATE INDEX IF NOT EXISTS idx_complaints_status ON complaints(status)")
except:
    pass


# =========================
# OPTIONAL: Create a default admin user (only if not exists)
# NOTE: Your admin login currently uses hardcoded admin/admin123,
# so this is optional.
# =========================
# If you WANT DB admin instead of hardcoded later, keep this.
# try:
#     cursor.execute("""
#         INSERT OR IGNORE INTO users(username, email, phone, password, is_admin, is_blocked)
#         VALUES(?, ?, ?, ?, 1, 0)
#     """, ("admin", "admin@gmail.com", "9999999999", "admin123"))
# except:
#     pass


conn.commit()
conn.close()

print("✅ Database created/updated successfully")