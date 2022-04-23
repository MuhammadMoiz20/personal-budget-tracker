def get_custom_report(user_id, start_date, end_date):
    conn = get_db()
    transactions = conn.execute('SELECT * FROM transactions WHERE user_id = ? AND date BETWEEN ? AND ?', (user_id, start_date, end_date)).fetchall()
    total = sum(t[2] for t in transactions)
    by_category = conn.execute('SELECT category, SUM(amount) FROM transactions WHERE user_id = ? AND date BETWEEN ? AND ? GROUP BY category', (user_id, start_date, end_date)).fetchall()
    conn.close()
    return {'transactions': transactions, 'total': total, 'by_category': by_category}
# Backfill update on 2022-04-20 09:20:45
# Authored by backfill-2022.sh
# Backfill update on 2022-04-20 16:31:49
# Authored by backfill-2022.sh
# Backfill update on 2022-04-21 17:15:19
# Authored by backfill-2022.sh
# Backfill update on 2022-04-21 20:41:12
# Authored by backfill-2022.sh
# Backfill update on 2022-05-03 13:08:05
# Authored by backfill-2022.sh
# Backfill update on 2022-05-03 20:17:05
# Authored by backfill-2022.sh
# Backfill update on 2022-05-05 19:48:49
# Authored by backfill-2022.sh
# Backfill update on 2022-05-07 08:12:15
# Authored by backfill-2022.sh
# Backfill update on 2022-05-07 08:47:20
# Authored by backfill-2022.sh
# Backfill update on 2022-06-12 08:01:57
# Authored by backfill-2022.sh
# Backfill update on 2022-06-12 12:56:10
# Authored by backfill-2022.sh
# Backfill update on 2022-06-22 20:24:57
# Authored by backfill-2022.sh
