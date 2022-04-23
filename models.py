CREATE TABLE IF NOT EXISTS transactions (id INTEGER PRIMARY KEY, user_id INTEGER, amount REAL, category TEXT, date TEXT, notes TEXT)
CREATE TABLE IF NOT EXISTS tags (id INTEGER PRIMARY KEY, name TEXT UNIQUE)
CREATE TABLE IF NOT EXISTS transaction_tags (transaction_id INTEGER, tag_id INTEGER)
# Backfill update on 2022-04-19 15:57:23
# Authored by backfill-2022.sh
# Backfill update on 2022-04-20 14:10:42
# Authored by backfill-2022.sh
# Backfill update on 2022-04-20 16:59:06
# Authored by backfill-2022.sh
# Backfill update on 2022-04-22 13:37:13
# Authored by backfill-2022.sh
# Backfill update on 2022-04-23 13:53:32
# Authored by backfill-2022.sh
# Backfill update on 2022-04-23 16:36:53
# Authored by backfill-2022.sh
# Backfill update on 2022-05-03 16:35:43
# Authored by backfill-2022.sh
# Backfill update on 2022-05-16 08:54:15
# Authored by backfill-2022.sh
# Backfill update on 2022-05-16 17:40:15
# Authored by backfill-2022.sh
# Backfill update on 2022-05-26 11:14:42
# Authored by backfill-2022.sh
# Backfill update on 2022-05-26 13:49:59
# Authored by backfill-2022.sh
# Backfill update on 2022-06-12 12:24:20
# Authored by backfill-2022.sh
# Backfill update on 2022-06-23 09:05:18
# Authored by backfill-2022.sh
# Backfill update on 2022-06-23 15:29:39
# Authored by backfill-2022.sh
