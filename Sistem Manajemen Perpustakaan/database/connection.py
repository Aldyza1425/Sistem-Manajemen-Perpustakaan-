import os
import sqlite3

DATABASE_DIR = os.path.dirname(os.path.abspath(__file__))
DATABASE_FILE = os.path.join(DATABASE_DIR, "library.db")

def get_connection():
    """Return a connection to the SQLite database with row factory enabled."""
    conn = sqlite3.connect(DATABASE_FILE)
    conn.row_factory = sqlite3.Row
    # Enable foreign keys
    conn.execute("PRAGMA foreign_keys = ON;")
    return conn

def init_db():
    """Initialize database tables and seed default admin user."""
    # Ensure database directory exists
    if not os.path.exists(DATABASE_DIR):
        os.makedirs(DATABASE_DIR)
        
    conn = get_connection()
    cursor = conn.cursor()
    
    # 1. Table: user
    cursor.execute("""
    CREATE TABLE IF NOT EXISTS user (
        id_user   INTEGER PRIMARY KEY AUTOINCREMENT,
        username  TEXT NOT NULL UNIQUE,
        password  TEXT NOT NULL
    );
    """)
    
    # 2. Table: buku
    cursor.execute("""
    CREATE TABLE IF NOT EXISTS buku (
        id_buku   INTEGER PRIMARY KEY AUTOINCREMENT,
        judul     TEXT NOT NULL,
        penulis   TEXT NOT NULL,
        tahun     INTEGER,
        stok      INTEGER DEFAULT 0
    );
    """)
    
    # 3. Table: anggota
    cursor.execute("""
    CREATE TABLE IF NOT EXISTS anggota (
        id_anggota INTEGER PRIMARY KEY AUTOINCREMENT,
        nama       TEXT NOT NULL,
        alamat     TEXT,
        telepon    TEXT
    );
    """)
    
    # 4. Table: peminjaman
    cursor.execute("""
    CREATE TABLE IF NOT EXISTS peminjaman (
        id_pinjam       INTEGER PRIMARY KEY AUTOINCREMENT,
        id_buku         INTEGER NOT NULL,
        id_anggota      INTEGER NOT NULL,
        tanggal_pinjam  TEXT NOT NULL,
        tanggal_kembali TEXT,
        FOREIGN KEY (id_buku)    REFERENCES buku(id_buku) ON DELETE CASCADE,
        FOREIGN KEY (id_anggota) REFERENCES anggota(id_anggota) ON DELETE CASCADE
    );
    """)
    
    # Seed default admin user if table is empty
    cursor.execute("SELECT COUNT(*) FROM user WHERE username = 'admin'")
    if cursor.fetchone()[0] == 0:
        cursor.execute("INSERT INTO user (username, password) VALUES (?, ?)", ("admin", "admin123"))
        
    # Migrate any existing date values from YYYY-MM-DD to DD-MM-YYYY
    migrate_dates(conn)
        
    conn.commit()
    conn.close()

def migrate_dates(conn):
    """Migrate any existing dates in peminjaman table from YYYY-MM-DD to DD-MM-YYYY."""
    import datetime
    cursor = conn.cursor()
    try:
        cursor.execute("SELECT id_pinjam, tanggal_pinjam, tanggal_kembali FROM peminjaman")
        rows = cursor.fetchall()
        for row in rows:
            id_pinjam = row['id_pinjam']
            tgl_pinjam = row['tanggal_pinjam']
            tgl_kembali = row['tanggal_kembali']
            
            new_pinjam = tgl_pinjam
            new_kembali = tgl_kembali
            
            def convert_date(date_str):
                if not date_str:
                    return date_str
                for fmt in ("%Y-%m-%d", "%Y-%m-%j", "%Y-%m-%d %H:%M:%S"):
                    try:
                        dt = datetime.datetime.strptime(date_str.strip(), fmt)
                        return dt.strftime("%d-%m-%Y")
                    except ValueError:
                        pass
                return date_str
            
            if tgl_pinjam and len(tgl_pinjam.split("-")[0]) == 4:
                new_pinjam = convert_date(tgl_pinjam)
            if tgl_kembali and len(tgl_kembali.split("-")[0]) == 4:
                new_kembali = convert_date(tgl_kembali)
                
            if new_pinjam != tgl_pinjam or new_kembali != tgl_kembali:
                cursor.execute(
                    "UPDATE peminjaman SET tanggal_pinjam = ?, tanggal_kembali = ? WHERE id_pinjam = ?",
                    (new_pinjam, new_kembali, id_pinjam)
                )
    except Exception as e:
        print("Error migrating dates:", e)

if __name__ == "__main__":
    init_db()
    print("Database initialized successfully at:", DATABASE_FILE)
