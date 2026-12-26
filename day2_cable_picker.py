# Ask for distance in meters and convert text into a whole number
distance = int(input("Enter cable distance in meters (example: 50, 300, 2000): "))

# Pick the right CCNA cable based on distance
if distance <= 0:
    print("Error: Please enter a number greater than 0.")
elif distance <= 100:
    print("Use Copper UTP (Cat5e/Cat6) — cheapest, works up to 100m.")
elif distance <= 550:
    print("Use Multimode Fiber (MMF) — best for buildings & data centers up to ~550m.")
else:
    print("Use Single-Mode Fiber (SMF) — laser fiber for long links (10km+).")

