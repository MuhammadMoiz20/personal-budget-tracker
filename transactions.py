def add_transaction(user_id, amount, category, date, notes=''):
    conn = get_db()
    conn.execute('INSERT INTO transactions (user_id, amount, category, date, notes) VALUES (?, ?, ?, ?, ?)',
                (user_id, amount, category, date, notes))
    conn.commit()
    conn.close()
# Backfill update on 2022-04-08 19:14:01
# Authored by backfill-2022.sh
# Backfill update on 2022-04-21 17:10:11
# Authored by backfill-2022.sh
# Backfill update on 2022-04-23 08:38:13
# Authored by backfill-2022.sh
# Backfill update on 2022-04-23 17:45:52
# Authored by backfill-2022.sh
# Backfill update on 2022-04-23 19:00:15
# Authored by backfill-2022.sh
# Backfill update on 2022-04-23 19:41:56
# Authored by backfill-2022.sh
# Backfill update on 2022-05-03 16:40:40
# Authored by backfill-2022.sh
# Backfill update on 2022-05-05 09:59:09
# Authored by backfill-2022.sh
# Backfill update on 2022-05-06 10:53:34
# Authored by backfill-2022.sh
# Backfill update on 2022-06-02 14:00:15
# Authored by backfill-2022.sh
# Backfill update on 2022-06-12 20:55:57
# Authored by backfill-2022.sh
# Backfill update on 2022-06-13 19:57:29
# Authored by backfill-2022.sh
# Backfill update on 2022-06-22 13:03:12
# Authored by backfill-2022.sh
# Backfill update on 2022-06-22 13:37:01
# Authored by backfill-2022.sh
# Backfill update on 2022-06-22 16:06:01
# Authored by backfill-2022.sh
# Backfill update on 2022-06-23 20:13:14
# Authored by backfill-2022.sh
