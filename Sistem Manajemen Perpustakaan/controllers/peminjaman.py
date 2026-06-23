from database.connection import get_connection

def add_peminjaman(id_buku, id_anggota, tanggal_pinjam, tanggal_kembali):
    """
    Record a new book loan transaction.
    Decreases book stock by 1 inside a transaction.
    Raises ValueError if book stock is not available.
    """
    import datetime
    
    if not id_buku or not id_anggota:
        raise ValueError("Pilih buku dan anggota terlebih dahulu.")
    if not tanggal_pinjam.strip():
        raise ValueError("Tanggal pinjam tidak boleh kosong.")
        
    try:
        datetime.datetime.strptime(tanggal_pinjam.strip(), "%d-%m-%Y")
    except ValueError:
        raise ValueError("Format Tanggal Pinjam harus DD-MM-YYYY (contoh: 23-06-2026).")
        
    if tanggal_kembali and tanggal_kembali.strip():
        try:
            datetime.datetime.strptime(tanggal_kembali.strip(), "%d-%m-%Y")
        except ValueError:
            raise ValueError("Format Tanggal Kembali harus DD-MM-YYYY (contoh: 30-06-2026).")
        
    conn = get_connection()
    cursor = conn.cursor()
    
    try:
        # Check current stock of the book
        cursor.execute("SELECT stok, judul FROM buku WHERE id_buku = ?", (id_buku,))
        book = cursor.fetchone()
        if not book:
            raise ValueError("Buku tidak ditemukan.")
            
        current_stock = book['stok']
        if current_stock <= 0:
            raise ValueError(f"Stok buku '{book['judul']}' sudah habis.")
            
        # Record the transaction
        cursor.execute(
            """
            INSERT INTO peminjaman (id_buku, id_anggota, tanggal_pinjam, tanggal_kembali)
            VALUES (?, ?, ?, ?)
            """,
            (id_buku, id_anggota, tanggal_pinjam.strip(), tanggal_kembali.strip())
        )
        
        # Decrement stock
        cursor.execute(
            "UPDATE buku SET stok = stok - 1 WHERE id_buku = ?",
            (id_buku,)
        )
        
        conn.commit()
    except Exception as e:
        conn.rollback()
        raise e
    finally:
        conn.close()

def get_peminjaman_history():
    """Retrieve all loan transactions with book titles and member names."""
    conn = get_connection()
    cursor = conn.cursor()
    cursor.execute(
        """
        SELECT 
            p.id_pinjam, 
            b.id_buku,
            b.judul AS judul_buku, 
            a.id_anggota,
            a.nama AS nama_anggota, 
            p.tanggal_pinjam, 
            p.tanggal_kembali
        FROM peminjaman p
        JOIN buku b ON p.id_buku = b.id_buku
        JOIN anggota a ON p.id_anggota = a.id_anggota
        ORDER BY p.id_pinjam DESC
        """
    )
    rows = cursor.fetchall()
    conn.close()
    return rows

def get_available_books():
    """Retrieve all books that have stock > 0."""
    conn = get_connection()
    cursor = conn.cursor()
    cursor.execute("SELECT * FROM buku WHERE stok > 0")
    rows = cursor.fetchall()
    conn.close()
    return rows
