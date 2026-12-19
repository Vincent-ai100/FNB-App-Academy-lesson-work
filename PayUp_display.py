# Create a cleanup for payment display

event = input("What was the event or occasion? ")
cost = float(input("How much was it? "))
service_charge = int(input("Was there a tip or a service charge? 30 for 30%: "))
group_size = int(input("How many people were in your group? "))
grand_total = input("What was the grand total?: ")
total_per_person = input("What was the total per person?: ")

service_charge_total = input(cost * service_charge / 100)
grand_total = input(cost + service_charge_total)
total_per_person = input(grand_total / group_size)

print("Welcome to PayUp!")
print() 
print(f"Here's the breakdown for {event}:")
print()
print(f"Cost: ${cost:.2f}")
print(f"Service charges: ${service_charge_total:.2f}")
print(f"Group size: {group_size}")
print(f"Grand total: ${grand_total:.2f}")
print()
print(f"Each person must PayUp: ${total_per_person:.2f}")