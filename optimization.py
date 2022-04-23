def optimize_queries():
    conn = get_db()
    conn.execute('CREATE INDEX IF NOT EXISTS idx_transactions_user ON transactions(user_id)')
    conn.execute('CREATE INDEX IF NOT EXISTS idx_transactions_date ON transactions(date)')
    conn.execute('CREATE INDEX IF NOT EXISTS idx_transactions_category ON transactions(category)')
    conn.commit()
    conn.close()
