PRODUCTS = [
    {"id": 1, "name": "Starter Pack", "price_cents": 5000},   # $50.00
    {"id": 2, "name": "Pro Pack",     "price_cents": 12000},  # $120.00
    {"id": 3, "name": "Lite Pack",    "price_cents": 2500},   # $25.00
]

def get_product(pid: int):
    for p in PRODUCTS:
        if p['id'] == pid:
            return p
    return None
