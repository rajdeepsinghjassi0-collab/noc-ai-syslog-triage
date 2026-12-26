devices = {
    "client": "Requests data (example: your phone or PC).",
    "server": "Provides data to clients (example: YouTube server).",
    "switch": "Connects devices inside the SAME local network (LAN).",
    "router": "Connects DIFFERENT networks together (office to Internet).",
    "firewall": "Monitors and blocks unsafe traffic like a security guard.",
}

choice = input("Type a device (client, server, switch, router, firewall): ").strip().lower()

if choice in devices:
    print("Job:", devices[choice])
else:
    print("Device not found. Check spelling and try again.")
