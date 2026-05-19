def calculate_total(price, quantity, tax_percent):
    total = price * quantity
    total += total*tax_percent/100
    return total





def main():
    price = 100
    quantity = 2
    tax = 10
    total = calculate_total(price, quantity, tax)
    print(f"Total amount: {total}")


main()
