def import_from_csv(filename, user_id):
    imported = 0
    with open(filename, 'r') as f:
        reader = csv.reader(f)
        next(reader)  # Skip header
        for row in reader:
            if len(row) >= 3:
                conn = get_db()
                conn.execute('INSERT INTO transactions (user_id, amount, category, date) VALUES (?, ?, ?, ?)',
                            (user_id, float(row[1]), row[2], row[3]))
                conn.commit()
                conn.close()
                imported += 1
    return imported
