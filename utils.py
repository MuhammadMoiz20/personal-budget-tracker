    # Fixed: Handle various date formats
from datetime import datetime
def parse_date(date_str):
    for fmt in ['%Y-%m-%d', '%m/%d/%Y', '%d/%m/%Y']:
        try:
            return datetime.strptime(date_str, fmt).strftime('%Y-%m-%d')
        except ValueError:
            continue
    raise ValueError('Invalid date format')
