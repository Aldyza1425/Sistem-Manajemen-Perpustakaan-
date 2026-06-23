from database.connection import get_connection

def verify_login(username, password):
    """Verify login credentials. Returns True if correct, False otherwise."""
    conn = get_connection()
    cursor = conn.cursor()
    cursor.execute("SELECT * FROM user WHERE username = ? AND password = ?", (username, password))
    user = cursor.fetchone()
    conn.close()
    return user is not None
