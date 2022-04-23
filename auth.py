from werkzeug.security import generate_password_hash, check_password_hash
def register(username, password):
    conn = get_db()
    conn.execute('INSERT INTO users (username, password) VALUES (?, ?)', (username, generate_password_hash(password)))
    conn.commit()
    conn.close()
def login(username, password):
    conn = get_db()
    user = conn.execute('SELECT * FROM users WHERE username = ?', (username,)).fetchone()
    conn.close()
    return user and check_password_hash(user[2], password)
