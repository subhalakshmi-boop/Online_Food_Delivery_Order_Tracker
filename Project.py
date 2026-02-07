orders = {}
while True:
    print("\n------ FOOD DELIVERY SYSTEM ------")
    print("1. Place Order")
    print("2. Update Order Status")
    print("3. Track Order")
    print("4. Show All Orders")
    print("5. Exit")
    choice = int(input("Enter choice: "))
    if choice == 1:
        order_id = input("Enter Order ID: ")
        item = input("Enter Food Item: ")
        orders[order_id] = {"item": item, "status": "Order Placed"}
        print("Order placed successfully!")
    elif choice == 2:
        order_id = input("Enter Order ID: ")
        if order_id in orders:
            print("1.Preparing 2.Out for Delivery 3.Delivered")
            s = int(input("Select status: "))

            if s == 1:
                orders[order_id]["status"] = "Preparing"
            elif s == 2:
                orders[order_id]["status"] = "Out for Delivery"
            elif s == 3:
                orders[order_id]["status"] = "Delivered"

            print("Status updated!")
        else:
            print("Order not found")
    elif choice == 3:
        order_id = input("Enter Order ID: ")
        if order_id in orders:
            print("Item :", orders[order_id]["item"])
            print("Status :", orders[order_id]["status"])
        else:
            print("Order not found")
    elif choice == 4:
        if len(orders) == 0:
            print("No orders yet")
        else:
            for oid in orders:
                print(oid, "-", orders[oid]["item"], "-", orders[oid]["status"])
    elif choice == 5:
        print("System Closed")
        break

    else:
        print("Invalid choice")
