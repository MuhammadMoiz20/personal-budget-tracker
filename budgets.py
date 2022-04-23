def set_budget(user_id, category, limit):
    conn = get_db()
    conn.execute('INSERT OR REPLACE INTO budgets (user_id, category, monthly_limit) VALUES (?, ?, ?)', (user_id, category, limit))
    conn.commit()
    conn.close()
# Backfill update on 2022-04-15 12:48:38
# Authored by backfill-2022.sh
# Backfill update on 2022-04-19 19:05:03
# Authored by backfill-2022.sh
# Backfill update on 2022-04-20 20:32:16
# Authored by backfill-2022.sh
# Backfill update on 2022-04-21 17:13:54
# Authored by backfill-2022.sh
# Backfill update on 2022-04-21 18:13:49
# Authored by backfill-2022.sh
# Backfill update on 2022-04-22 09:30:38
# Authored by backfill-2022.sh
# Backfill update on 2022-05-04 17:52:32
# Authored by backfill-2022.sh
# Backfill update on 2022-05-05 08:40:08
# Authored by backfill-2022.sh
# Backfill update on 2022-05-21 15:08:10
# Authored by backfill-2022.sh
# Backfill update on 2022-06-02 18:49:15
# Authored by backfill-2022.sh
# Backfill update on 2022-06-12 10:01:00
# Authored by backfill-2022.sh
# Backfill update on 2022-06-13 09:41:56
# Authored by backfill-2022.sh
