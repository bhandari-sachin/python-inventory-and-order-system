def money(x: float) -> str:
    return f"{float(x):.2f}"

def show_products(products):
    if not products:
        print("(No products)")
        return
    print("\nCode   Name                         Price    Stock")
    print("-----  ---------------------------  -------  -----")
    for p in products:
        print(f"{p.product_code:<5}  {p.name[:27]:<27}  {money(p.price):>7}  {p.stock:>5}")

def show_cart(cart_items):
    if not cart_items:
        print("(Cart is empty)")
        return
    total = 0.0
    print("\nCode   Name                         Qty  Price    Subtotal")
    print("-----  ---------------------------  ---  -------  --------")
    for ci in cart_items:
        p = ci.product
        sub = float(p.price) * ci.qty
        total += sub
        print(f"{p.product_code:<5}  {p.name[:27]:<27}  {ci.qty:>3}  {money(p.price):>7}  {money(sub):>8}")
    print(f"\nCart subtotal: {money(total)}")
