
'''''
Program name = Fuel Bill System
Author = Ebube vincent Okutalukwe , Adrian Gorny, Jack Boutilier
description: Caculates Fuel cost (Gas or Oil) with discounts  and GST based on province 
date : 21-09-2025
'''''
oil_cost_per_litre = 1.27
gas_cost_per_litre = 1.07
oil_litres_per_case = 12
oil_discount = 8
gas_discount = 4000
discount_rate = 0.10

GST_LOW = 0.05
GST_ON = 0.13
GST_HIGH = 0.15

fuel_type = input("Enter G for Gas or O for Oil: ").strip().lower()
if fuel_type not in ["g", "o"]:
    print("Error: invalid fuel type")
    exit()

quantity = int(input("Enter quantity (litres for gas, cases for oil): "))
if quantity <= 0:
    print("Error: invalid quantity")
    exit()

province = input("Enter province (e.g., AB, ON, NS): ").strip().upper()

if fuel_type == "o":
    litres = quantity * oil_litres_per_case
    cost_per_litre = oil_cost_per_litre
    if quantity > oil_discount:
        cost_per_litre *= (1 - discount_rate)

elif fuel_type == "g":
    litres = quantity
    cost_per_litre = gas_cost_per_litre
    if litres > gas_discount:
        cost_per_litre *= (1 - discount_rate)

subtotal = litres * cost_per_litre

if province in ["AB", "BC", "MB", "NT", "NU", "QC", "SK", "YT"]:
    gst_rate = GST_LOW
elif province == "ON":
    gst_rate = GST_ON
else:
    gst_rate = GST_HIGH

gst_amount = subtotal * gst_rate
total = subtotal + gst_amount

print("\n------- Invoice ------")
print(f"Fuel type: {'Gas' if fuel_type == 'g' else 'Oil'}")
print(f"Quantity: {quantity} {'litres' if fuel_type == 'g' else 'cases'}")
print(f"Subtotal: ${subtotal:.2f}")
print(f"GST ({gst_rate*100:.0f}%): ${gst_amount:.2f}")
print(f"Total bill: ${total:.2f}")
print("----------------------")



