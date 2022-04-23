import csv
def export_to_csv(expenses, filename):
    with open(filename, 'w', newline='') as f:
        writer = csv.writer(f)
        writer.writerow(['ID', 'Amount', 'Category', 'Date'])
        writer.writerows(expenses)
