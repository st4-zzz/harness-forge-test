from shop.orders import calc


def report(orders):
    return [calc(o) for o in orders]
