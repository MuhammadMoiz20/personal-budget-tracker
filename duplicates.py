def find_duplicates(user_id):
    conn = get_db()
    duplicates = conn.execute('SELECT category, date, COUNT(*), SUM(amount) FROM transactions WHERE user_id = ? GROUP BY category, date, amount HAVING COUNT(*) > 1', (user_id,)).fetchall()
    conn.close()
    return duplicates
