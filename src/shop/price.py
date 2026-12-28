TAX = 0.20


def with_tax(amount):
    return round(amount * (1 + TAX), 2)
