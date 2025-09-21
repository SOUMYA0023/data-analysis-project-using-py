def display_menu():
    """Display the burger menu with serial numbers and prices."""
    print("\n" + "="*50)
    print("           BURGER MENU")
    print("="*50)
    print("sr.  name        price")
    print("-" * 25)
    print("1.   aloo tikki  $5")
    print("2.   maharaja    $10")
    print("3.   mac special $15")
    print("="*50)

def get_menu_items():
    """Return a dictionary of menu items with their prices."""
    return {
        1: {"name": "aloo tikki", "price": 5.0},
        2: {"name": "maharaja", "price": 10.0},
        3: {"name": "mac special", "price": 15.0}
    }

def get_order():
    """Get order from user with quantities."""
    menu_items = get_menu_items()
    order = []
    
    while True:
        try:
            # Display menu
            display_menu()
            
            # Get item selection
            choice = int(input("\nSelect an item by serial number (1-3): "))
            if choice not in menu_items:
                print("Invalid choice! Please select 1, 2, or 3.")
                continue
                
            # Get quantity
            quantity = int(input("How many quantity? "))
            if quantity <= 0:
                print("Quantity must be positive!")
                continue
                
            # Add to order
            item = menu_items[choice]
            order.append({
                "sr": choice,
                "name": item["name"],
                "price": item["price"],
                "quantity": quantity,
                "total_price": item["price"] * quantity
            })
            
            print(f"Added {quantity} x {item['name']} to your order.")
            
            # Ask if user wants to add more items
            add_more = input("\nDo you want to add another item? (yes/no): ").lower().strip()
            if add_more != 'yes':
                break
                
        except ValueError:
            print("Invalid input! Please enter a valid number.")
        except KeyboardInterrupt:
            print("\nOrder cancelled.")
            return []
    
    return order

def get_additional_charges(subtotal):
    """Get student discount, delivery charge, and tip from user."""
    charges = {
        "student_discount": 0.0,
        "delivery_charge": 0.0,
        "tip": 0.0
    }
    
    # Student discount
    student = input("\nAre you a student? (yes/no): ").lower().strip()
    if student == 'yes':
        charges["student_discount"] = subtotal * 0.20
        print(f"Student discount applied: 20% (${charges['student_discount']:.2f})")
    
    # Delivery charge
    delivery = input("Do you want delivery? (yes/no): ").lower().strip()
    if delivery == 'yes':
        charges["delivery_charge"] = subtotal * 0.05
        print(f"Delivery charge applied: 5% (${charges['delivery_charge']:.2f})")
    
    # Tip
    tip_choice = input("Do you want to give a tip? (yes/no): ").lower().strip()
    if tip_choice == 'yes':
        print("\nTip options:")
        print("1. $2")
        print("2. $5")
        print("3. $10")
        
        while True:
            try:
                tip_option = int(input("Select tip amount (1-3): "))
                if tip_option == 1:
                    charges["tip"] = 2.0
                    break
                elif tip_option == 2:
                    charges["tip"] = 5.0
                    break
                elif tip_option == 3:
                    charges["tip"] = 10.0
                    break
                else:
                    print("Invalid choice! Please select 1, 2, or 3.")
            except ValueError:
                print("Invalid input! Please enter a valid number.")
    
    return charges

def generate_bill(order, charges):
    """Generate and display the final bill."""
    if not order:
        print("No items in order. Bill not generated.")
        return
    
    # Calculate subtotal
    subtotal = sum(item["total_price"] for item in order)
    
    # Calculate final total
    total = subtotal - charges["student_discount"] + charges["delivery_charge"] + charges["tip"]
    
    # Display bill
    print("\n" + "*" * 50)
    print("           FINAL BILL")
    print("*" * 50)
    print("sr.  name        price  quantity  total_price")
    print("-" * 50)
    
    for item in order:
        print(f"{item['sr']}.   {item['name']:<10} ${item['price']:<4} {item['quantity']:<8} ${item['total_price']:.2f}")
    
    print("-" * 50)
    print(f"                   Subtotal: ${subtotal:.2f}")
    
    if charges["student_discount"] > 0:
        print(f"Student Discount (20%):    - ${charges['student_discount']:.2f}")
    
    if charges["delivery_charge"] > 0:
        print(f"Delivery Charge (5%):      + ${charges['delivery_charge']:.2f}")
    
    if charges["tip"] > 0:
        print(f"Tip:                       + ${charges['tip']:.2f}")
    
    print("-" * 50)
    print(f"Total Bill:                 ${total:.2f}")
    print("-" * 50)
    print("thank you and come again >>>>>>>>>>>>>>>>>>>>>>>>>>")

def main():
    """Main function to run the burger billing system."""
    print("Welcome to the Burger Billing System!")
    print("=" * 50)
    
    # Get order from user
    order = get_order()
    
    if not order:
        print("No order placed. Goodbye!")
        return
    
    # Calculate subtotal
    subtotal = sum(item["total_price"] for item in order)
    
    # Get additional charges
    charges = get_additional_charges(subtotal)
    
    # Generate and display bill
    generate_bill(order, charges)

if __name__ == "__main__":
    main()
