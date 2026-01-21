
repair_order = []

def book_repair():

    customer_name = input("Enter your name : ")
    device_type = input("Enter your device type : ")
    issue = input("Enter device issue : ")
    due_date = input("Enter due date : ")

    order = {
        "name": customer_name,
        "device_type": device_type,
        "issue": issue,
        "due_date": due_date
    }

    repair_order.append(order)      
    print("Repair order booked successfully!")
    print(order)


def billing():

    if not repair_order:
        print("No repair order available")
        return

    print("------------- Generate Billing --------------- ")

    part_cost = float(input("Enter part cost : "))
    repair_fees = float(input("Enter Repair Fees : "))
    tax_percentage = float(input("Enter tax percentage : "))
    discount = float(input("Enter discount : "))

    sub_total = part_cost + repair_fees
    tax_amount = (sub_total * tax_percentage) / 100
    total_amount = sub_total + tax_amount - discount

    print("\n-------------- BILL SUMMARY --------------")
    print(f"Part Cost        : ₹{part_cost}")
    print(f"Repair Fees      : ₹{repair_fees}")
    print(f"Subtotal         : ₹{sub_total}")
    print(f"Tax ({tax_percentage}%)     : ₹{tax_amount}")
    print(f"Discount         : ₹{discount}")
    print("-----------------------------------------")
    print(f"Final Amount     : ₹{total_amount}")
    print("-----------------------------------------")
    print("Billing Generated Successfully!")


# ================= MAIN MENU =================

while True:

    print("\n========== FixTrack Menu ==========")
    print("1. Book Repair Order")
    print("2. Generate Bill")
    print("3. Exit")

    choice = int(input("Enter your choice (1-3) : "))

    if choice == 1:
        book_repair()
    elif choice == 2:
        billing()
    elif choice == 3:
        print("Thank You for SHOPPING! VISIT AGAIN!")
        break
    else:
        print("Invalid choice. Please try again.")


