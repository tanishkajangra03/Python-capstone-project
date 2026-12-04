print("==============================")
print("Welcome To Python CAFE")
print("==============================")

name = input("Enter Your Name : ")

#MENU


order_total = 0  #It stores total bill.

order_items = [] #It stores all the ordered items.

while True:
     
    print("-------MENU-------")
    print("1. Burgur       == Rs.80")
    print("2. Pizza        == Rs.100")
    print("3. Coffee       == Rs.50")
    print("4. Sandwich     == Rs.80")
    print("5. Cold Coffee  == Rs.70")
    print("6. French Fries == Rs.70")
    

    item_1 = int(input("Enter Your Order No. : "))

    if item_1 == 1:
        quantity = int(input("Enter Burgur Quantity : "))
        price = 80
        order_total += price *  quantity
        order_items.append(("Burgur", quantity, price * quantity))
        # print("Burgur added to your order")

    elif item_1 == 2:
        quantity = int(input("Enter Pizza Quantity : "))
        price = 100
        order_total += price * quantity
        order_items.append(("Pizza", quantity, price * quantity))
        # print("Pizza added to your order")

    elif item_1 == 3:
        quantity = int(input("Enter Coffee Quantity : "))
        price = 50
        order_total += price * quantity
        order_items.append(("coffee", quantity, price * quantity))
        # print("Coffee is added in your order")

    elif item_1 == 4:
        quantity = int(input("Enter Sandwich Quantity : "))
        price = 80
        order_total += price * quantity
        order_items.append(("Sandwich", quantity, price * quantity))
        # print("Sandwich has added in your order")

    elif item_1 == 5:
        quantity = int(input("Enter Cold Coffee Quantity : "))
        price = 70
        order_total += price * quantity
        order_items.append(("Cold coffee", quantity, price * quantity))
        # print("Cold Coffee is added in your order")

    elif item_1 == 6:
        quantity = int(input("Enter French Fries Quantity : "))
        price = 70
        order_total += price * quantity
        order_items.append(("French Fries", quantity, price * quantity))
        # print("French Fries is added in your order")

    else:
        print("Invalid choise ! Select another item")

    choice = input(
        "Do you want to order anything else? (yes/no): "
    ).lower()

    if choice == "no":
        break

print("============================ YOUR ORDER SUMMARY ================================")
print(f"{'Item Name':<25}  {'quantity':<15}  {'price':>20}")
print("-" * 80)
for item in order_items:

    print(f"{item[0]:<25}  Quantity : {item[1]:<15}   price : RS{item[2]:<10}")

print("-" * 80)

print("-" * 80)

print("Your Total Bill : " , order_total)
print("-" * 80)
# Choise Payment Method

while True:
    print("--- Choise Payment Method : ---")
    print("1. Cash")
    print("2. Card")
    print("3. UPI")

    pay = int(input("Enter Your Payment Method : "))

    if pay == 1:
        print("Payment Method : Cash ")
        break

    elif pay == 2:
        print("Payment Method : Card")
        break

    elif pay == 3:
        print("Payment Method : UPI")
        break

    else:
        print("Invalid payment choise ! Try again.")

print("Order Status : Confirmed")
print("Thank You : ", name)
print("Your Order Serve in few Minutes ! Please Wait...")
print("============================================================")