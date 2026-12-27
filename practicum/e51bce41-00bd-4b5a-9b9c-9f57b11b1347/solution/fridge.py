import datetime as dt
from decimal import Decimal

DATE_FORMAT = '%Y-%m-%d'

goods = {
    'Пельмени Универсальные': [
        {'amount': Decimal('0.5'), 'expiration_date': dt.date(2023, 7, 15)},
        {'amount': Decimal('2'), 'expiration_date': dt.date(2023, 8, 1)},
    ],
    'Вода': [
        {'amount': Decimal('1.5'), 'expiration_date': None},
    ],
}


def add(items, title, amount, expiration_date=None):
    if title not in items:
        items[title] = []
    if expiration_date is not None:
        expiration_date = dt.datetime.strptime(
            expiration_date, DATE_FORMAT
        ).date()
    items[title].append({
        'amount': amount,
        'expiration_date': expiration_date,
    })


def add_by_note(items, note):
    parts = note.split()
    expiration_date = None
    if _is_date(parts[-1]):
        expiration_date = parts[-1]
        amount = Decimal(parts[-2])
        title = ' '.join(parts[:-2])
    else:
        amount = Decimal(parts[-1])
        title = ' '.join(parts[:-1])
    add(items, title, amount, expiration_date)


def _is_date(value):
    try:
        dt.datetime.strptime(value, DATE_FORMAT)
    except ValueError:
        return False
    return True


def find(items, needle):
    needle = needle.lower()
    result = []
    for title in items:
        if needle in title.lower():
            result.append(title)
    return result


def get_amount(items, needle):
    product_amount = Decimal('0')
    for title in find(items, needle):
        for part in items[title]:
            product_amount += part['amount']
    return product_amount


def get_expired(items, in_advance_days=0):
    result = []
    today = dt.date.today()
    deadline = today + dt.timedelta(days=in_advance_days)
    for title, parts in items.items():
        amount = Decimal('0')
        for part in parts:
            expiration_date = part['expiration_date']
            if expiration_date is not None and expiration_date <= deadline:
                amount += part['amount']
        if amount > 0:
            result.append((title, amount))
    return result
