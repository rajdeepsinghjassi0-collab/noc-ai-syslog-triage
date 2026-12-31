# Mini Cisco IOS CLI Simulator (Day 4)
mode = "user"

print("Cisco IOS Simulator started. Type 'quit' to exit.")

while True:
    if mode == "user":
        prompt = "Router> "
    elif mode == "privileged":
        prompt = "Router# "
    else:
        prompt = "Router(config)# "

    cmd = input(prompt).strip().lower()

    if cmd == "quit":
        print("Session closed.")
        break
    elif mode == "user" and cmd == "enable":
        mode = "privileged"
    elif mode == "privileged" and cmd in ("configure terminal", "conf t"):
        mode = "config"
    elif mode == "config" and cmd == "exit":
        mode = "privileged"
    elif mode == "privileged" and cmd == "disable":
        mode = "user"
    elif mode == "privileged" and cmd in ("write memory", "copy run start"):
        print("Building configuration... [OK] Saved to startup-config.")
    elif mode == "privileged" and cmd == "show ip interface brief":
        print("Gig0/0  192.168.1.1  YES  up  up")
    else:
       print("% Invalid command for this mode.")

