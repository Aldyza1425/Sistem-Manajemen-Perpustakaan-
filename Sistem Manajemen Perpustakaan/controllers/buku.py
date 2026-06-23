from database.connection import get_connection

def add_buku(judul, penulis, tahun, stok):
    """Add a new book to the database."""
    if not judul.strip() or not penulis.strip():
        raise ValueError("Judul dan Penulis tidak boleh kosong.")
    try:
        tahun_int = int(tahun)
        stok_int = int(stok)
    except ValueError:
        raise ValueError("Tahun dan Stok harus berupa angka.")
        
    conn = get_connection()
    cursor = conn.cursor()
    cursor.execute(
        "INSERT INTO buku (judul, penulis, tahun, stok) VALUES (?, ?, ?, ?)",
        (judul.strip(), penulis.strip(), tahun_int, stok_int)
    )
    conn.commit()
    conn.close()

def edit_buku(id_buku, judul, penulis, tahun, stok):
    """Update an existing book's details."""
    if not judul.strip() or not penulis.strip():
        raise ValueError("Judul dan Penulis tidak boleh kosong.")
    try:
        tahun_int = int(tahun)
        stok_int = int(stok)
    except ValueError:
        raise ValueError("Tahun dan Stok harus berupa angka.")
        
    conn = get_connection()
    cursor = conn.cursor()
    cursor.execute(
        "UPDATE buku SET judul = ?, penulis = ?, tahun = ?, stok = ? WHERE id_buku = ?",
        (judul.strip(), penulis.strip(), tahun_int, stok_int, id_buku)
    )
    conn.commit()
    conn.close()

def delete_buku(id_buku):
    """Delete a book by its ID and resequence all IDs to maintain order."""
    conn = get_connection()
    cursor = conn.cursor()
    cursor.execute("DELETE FROM buku WHERE id_buku = ?", (id_buku,))
    
    # Resequence remaining book IDs
    cursor.execute("SELECT id_buku FROM buku ORDER BY id_buku")
    books = cursor.fetchall()
    
    for index, book in enumerate(books, start=1):
        old_id = book['id_buku']
        new_id = index
        if old_id != new_id:
            cursor.execute("UPDATE peminjaman SET id_buku = ? WHERE id_buku = ?", (new_id, old_id))
            cursor.execute("UPDATE buku SET id_buku = ? WHERE id_buku = ?", (new_id, old_id))
            
    cursor.execute("UPDATE sqlite_sequence SET seq = ? WHERE name = 'buku'", (len(books),))
    conn.commit()
    conn.close()

def get_all_buku():
    """Retrieve all books from the database."""
    conn = get_connection()
    cursor = conn.cursor()
    cursor.execute("SELECT * FROM buku")
    rows = cursor.fetchall()
    conn.close()
    return rows

def search_buku(query):
    """Search books by title or author."""
    conn = get_connection()
    cursor = conn.cursor()
    q = f"%{query}%"
    cursor.execute(
        "SELECT * FROM buku WHERE judul LIKE ? OR penulis LIKE ?",
        (q, q)
    )
    rows = cursor.fetchall()
    conn.close()
    return rows
