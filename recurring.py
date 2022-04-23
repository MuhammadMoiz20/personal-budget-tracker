def add_recurring(user_id, amount, category, frequency):
    conn = get_db()
    conn.execute('INSERT INTO recurring_transactions (user_id, amount, category, frequency, last_date) VALUES (?, ?, ?, ?, date("now"))',
                (user_id, amount, category, frequency))
    conn.commit()
    conn.close()
