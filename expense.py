from decimal import Decimal, InvalidOperation

def summarize(entries):
    totals = {}
    for category, amount in entries:
        value = Decimal(str(amount))
        if not value.is_finite() or value <= 0 or not category.strip():
            raise ValueError("Enter a positive amount and category")
        category = category.strip().lower()
        totals[category] = totals.get(category, Decimal(0)) + value
    return totals

def main():
    entries = []
    while True:
        category = input("Category (blank to finish): ").strip()
        if not category:
            break
        amount = input("Amount: ")
        try:
            summarize([(category, amount)])
        except (ValueError, InvalidOperation):
            print("Invalid amount or category")
            continue
        entries.append((category, amount))
    totals = summarize(entries)
    for category, value in sorted(totals.items()):
        print(f"{category}: {value:.2f}")
    print(f"Total: {sum(totals.values(), Decimal(0)):.2f}")

if __name__ == "__main__":
    main()
