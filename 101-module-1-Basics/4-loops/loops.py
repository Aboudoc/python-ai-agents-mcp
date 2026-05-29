# Scan a list of ports 
ports = [80, 443, 8080, 8443]
for port in ports: 
    print(f"Scanning port {port}...")
    # Later we will replace this print() with actual network code!

# Keep asking the user for input until theyu type 'q'
while True:
    command = input("Enter command (q to quit): ")
    if command == 'q':
        print("Goodbye!")
        break
    print(f"You typed {command}") 