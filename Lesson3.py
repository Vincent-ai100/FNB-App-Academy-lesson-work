# Calculate the tip

Bill = f=float(input("Enter the bill: R"))
tip = 0.15 # Written in decimal

val_tip = Bill * tip 
total_cost = Bill + val_tip 

print(f"Here is the tip: {val_tip}")
print(f"Here is the tip: {round(val_tip, 2)} rounded")

print(f"Here is the total cost: {total_cost}")
print(f"Here is the total cost: {round(total_cost, 2)} rounded")