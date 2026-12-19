# A list containing dictionaries (variables) representing AWS servers
aws_servers = [
    {"name": "Web-Server-01", "type": "t3.micro", "status": "running"},
    {"name": "DB-Server-01", "type": "t3.medium", "status": "stopped"},
    {"name": "Testing-Env", "type": "t2.micro", "status": "running"}
]

def check_running_servers(server_list):
    print("--- Checking Active AWS Resources ---")
    # A loop to go through each server in the list
    for server in server_list:
        if server["status"] == "running":
            print(f"⚠️ ALERT: {server['name']} ({server['type']}) is active and costing money!")

# Call the function and pass our list into it
check_running_servers(aws_servers)
