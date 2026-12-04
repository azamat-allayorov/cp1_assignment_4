def read_amount(text):
    text = text.strip()
    if not text.isdigit() == True:
        raise ValueError("amount must be a whole number")
    text = int(text)
    if text < 1 or text > 6:
        raise ValueError("amount must be from 1 to 6")
    return text

def sell(stock, product, amount):
    pieces = stock[product]
    if amount > pieces:
        raise ValueError(f"only {pieces} left")
    else:
        stock[product] = pieces - amount

def handle_line(stock, line):
    if line.count(":") != 1:
        raise ValueError("use the format 'product: amount'")
    pieces = line.split()
    product_name = pieces[0].lower()
    amount = pieces[2]
    amount = read_amount(amount)
    sell(stock, product_name, amount)
    return (product_name, amount)

stock = {"racket": 5, "gloves": 6, "cap": 8, "bottle": 4}

sold = {}

accepted = 0
rejected = 0

while True:
    sale = input("Enter a sale: ")
    if sale.strip().lower() == "done":
        break
    try:
        product, amount = handle_line(stock, sale)
        sold[product] = sold.get(product, 0) + amount
        print(f"{sale} -> sold")
        accepted += 1
    except ValueError as error:
        rejected += 1
        print(f"{sale} -> {error}")
    except KeyError as error:
        rejected += 1
        print(f"{sale} -> unknown pruduct {error}")

print(f"Accepted sales: {accepted}")
print(f"Rejected sales: {rejected}")

if sold:
    print("Sold:")
    best_product = None
    best_amount = 0
    for product, amount in sold.items():
        print(f"  {product}: {amount}")
        if amount > best_amount:
            best_product = product
            best_amount = amount
    print(f"Best seller: {best_product} ({best_amount} pieces)")
else:
    print("Sold: none")

out_of_stock = [product for product, pieces in stock.items() if pieces == 0]
if out_of_stock:
    print(f"Out of stock: {', '.join(out_of_stock)}")
else:
    print("Out of stock: none")