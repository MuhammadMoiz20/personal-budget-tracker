def add_tag(transaction_id, tag_name):
    conn = get_db()
    conn.execute('INSERT OR IGNORE INTO tags (name) VALUES (?)', (tag_name,))
    tag_id = conn.execute('SELECT id FROM tags WHERE name = ?', (tag_name,)).fetchone()[0]
    conn.execute('INSERT OR IGNORE INTO transaction_tags (transaction_id, tag_id) VALUES (?, ?)', (transaction_id, tag_id))
    conn.commit()
    conn.close()
