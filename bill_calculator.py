# Build a bill calculator

product = input("Enter product name: ")

Unit_price = float(input("Enter the unit price:"))

quantity = int(input("enter the quantity:"))

discount_amount = float(input("Enter te discount amount:"))

sub_total= Unit_price * quantity

payable= sub_total -discount_amount

print("\n--- Bill Summary ---")
print(f"Product        : {product}")
print(f"Unit Price     : {Unit_price}")
print(f"Quantity       : {quantity}")
print(f"Subtotal       : {sub_total}")
print(f"Discount       : {discount_amount}")
print(f"Amount Payable : {payable}")
