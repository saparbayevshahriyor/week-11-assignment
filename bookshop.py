def read_amount(text):
    text = text.strip()
    if not text.isdigit():
        raise ValueError("amount must be a whole number")
    amount = int(text)
    if amount < 1 or amount > 10:
        raise ValueError("amount must be from 1 to 10")

    return amount

def sell(stock, title, amount):
    current_stock = stock[title]

    if amount > current_stock:
        raise ValueError(f"only {stock[title]} left")
    else:
        stock[title] = current_stock - amount

test = {"python": 5, "algebra": 3}
sell(test, "python", 2)
assert test == {"python": 3, "algebra": 3}

def handle_line(stock, line):
    if line.count(":") != 1:
        raise ValueError("use the format 'title: amount'")
    
    title_part, amount_part = line.split(":")
    
    title = title_part.strip().lower()
    amount = read_amount(amount_part)
    sell(stock, title, amount)
    return(title, amount)

stock = {"python": 5, "algebra": 3, "physics": 4, "history": 2}

sold = {}

accepted = 0
rejected = 0

while True:
    sale = input("Enter a sale: ")
    if sale.strip().lower() == "done":
        break

    try:
        sale_record = handle_line(stock, sale)
        title, amount = sale_record
    except ValueError as error:
        rejected += 1
        print(f"{sale}: {error}")
    except KeyError as error:
        rejected += 1
        print(f"{sale}: unknown book {error}")
    else:
        sold[title] = sold.get(title, 0) + amount
        accepted += 1
        print(f"{sale}: sold")

print(f"Accepted sales: {accepted}")
print(f"Rejected sales sales: {rejected}")

if not sold:
    print("Sold: none")
else:
    print("sold")

best_seller = ""
most_sold = 0

for title, count in sold.items():
    if count > most_sold:
        most_sold = count
        best_seller = title
print(f"Best seller: {best_seller}")


out_of_stock = [title for title,
                count in stock.items()
                if count == 0]

if out_of_stock:
    print(f"Out of stock: {", ".join(out_of_stock)}")

else:
    print("Out of stock: none")



