import shutil
def backup_database(backup_path):
    shutil.copy('budget.db', backup_path)
def restore_database(backup_path):
    shutil.copy(backup_path, 'budget.db')
