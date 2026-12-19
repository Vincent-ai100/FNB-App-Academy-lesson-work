event = input("What was the event or occasion? ")
cost = float(input("How much was it? "))
service_charge = int(input("Was there a tip or a service charge?: "))
group_size = int(input("How many people were in your group? "))

service_charge_total = input(cost * service_charge / 100)
                           