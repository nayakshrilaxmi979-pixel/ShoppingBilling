shoes = float(input("Enter shoes price: "))
clothes = float(input("Enter clothes price: "))
smartphone = float(input("Enter smartphone price: "))
smartwatch = float(input("Enter smartwatch price: "))
speaker = float(input("Enter Bluetooth speaker price: "))

total = shoes + clothes + smartphone + smartwatch + speaker

discount = total * 0.10
final_amount = total - discount

print("\n----- Shopping Bill -----")
print("Shoes:", shoes)
print("Clothes:", clothes)
print("Smartphone:", smartphone)
print("Smartwatch:", smartwatch)
print("Bluetooth Speaker:", speaker)
print("Total Amount:", total)
print("Discount:", discount)
print("Final Amount:", final_amount)