print("WELCOME TO HOTEL BOOKING SYSTEM")

name = input("Enter your name: ")

print("\nAvailable Rooms")
print("1. Single Room - Rs.1000")
print("2. Double Room - Rs.2000")
print("3. Deluxe Room - Rs.3000")

choice = int(input("Choose room (1-3): "))
days = int(input("Enter number of days: "))

if choice == 1:
    room = "Single"
    price = 1000
elif choice == 2:
    room = "Double"
    price = 2000
elif choice == 3:
    room = "Deluxe"
    price = 3000
else:
    print("Invalid room choice")
    exit()

total = price * days

print("\n--- BOOKING DETAILS ---")
print("Customer:", name)
print("Room:", room)
print("Days:", days)
print("Total Amount: Rs.", total)
print("Booking Successful!")