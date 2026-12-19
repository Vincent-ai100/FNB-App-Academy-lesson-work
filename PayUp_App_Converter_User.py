# Create a convert user input

event = input("What was the event?: ")
cost = input("What was the cost?: ")
service_charge = input("What was the service charge?: ")
group_size = input("What was the group size?: ")
grand_total = input("What was the grand total?: ")
total_per_person = input("What was the total per person?: ")

print("Welcome to PayUp! ")
print()
print(f"Here's the breakdown for {event}:")
print()
print(f"cost R{cost}:")
print(f"Service charges: R{service_charge}:")
print(f"Group size: {group_size}:")
print(f"Grand total: {grand_total}:")
print(f"Each person must PayUp: R{total_per_person}:")