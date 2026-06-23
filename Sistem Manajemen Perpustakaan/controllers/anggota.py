from database.connection import get_connection

def add_anggota(nama, alamat, telepon):
    """Add a new member to the database."""
    if not nama.strip():
        raise ValueError("Nama Anggota tidak boleh kosong.")
        
    conn = get_connection()
    cursor = conn.cursor()
    cursor.execute(
        "INSERT INTO anggota (nama, alamat, telepon) VALUES (?, ?, ?)",
        (nama.strip(), alamat.strip(), telepon.strip())
    )
    conn.commit()
    conn.close()

def edit_anggota(id_anggota, nama, alamat, telepon):
    """Update an existing member's details."""
    if not nama.strip():
        raise ValueError("Nama Anggota tidak boleh kosong.")
        
    conn = get_connection()
    cursor = conn.cursor()
    cursor.execute(
        "UPDATE anggota SET nama = ?, alamat = ?, telepon = ? WHERE id_anggota = ?",
        (nama.strip(), alamat.strip(), telepon.strip(), id_anggota)
    )
    conn.commit()
    conn.close()

def delete_anggota(id_anggota):
    """Delete a member by their ID and resequence all IDs to maintain order."""
    conn = get_connection()
    cursor = conn.cursor()
    cursor.execute("DELETE FROM anggota WHERE id_anggota = ?", (id_anggota,))
    
    # Resequence remaining member IDs
    cursor.execute("SELECT id_anggota FROM anggota ORDER BY id_anggota")
    members = cursor.fetchall()
    
    for index, member in enumerate(members, start=1):
        old_id = member['id_anggota']
        new_id = index
        if old_id != new_id:
            cursor.execute("UPDATE peminjaman SET id_anggota = ? WHERE id_anggota = ?", (new_id, old_id))
            cursor.execute("UPDATE anggota SET id_anggota = ? WHERE id_anggota = ?", (new_id, old_id))
            
    cursor.execute("UPDATE sqlite_sequence SET seq = ? WHERE name = 'anggota'", (len(members),))
    conn.commit()
    conn.close()

def get_all_anggota():
    """Retrieve all members from the database."""
    conn = get_connection()
    cursor = conn.cursor()
    cursor.execute("SELECT * FROM anggota")
    rows = cursor.fetchall()
    conn.close()
    return rows

def search_anggota(query):
    """Search members by name or phone number."""
    conn = get_connection()
    cursor = conn.cursor()
    q = f"%{query}%"
    cursor.execute(
        "SELECT * FROM anggota WHERE nama LIKE ? OR telepon LIKE ?",
        (q, q)
    )
    rows = cursor.fetchall()
    conn.close()
    return rows
