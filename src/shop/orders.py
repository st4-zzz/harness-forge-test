from shop.price import with_tax


def calc(lines):
    return with_tax(sum(q * p for q, p in lines))
