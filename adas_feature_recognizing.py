# ADAS feature database
adas_levels = {
    "BSW": 0, "LDW": 0, "FCW": 0, "REVERSE CAMERA": 0,
    "ACC": 1, "LKA": 1, "AEB": 1, "ESC": 1, "TSR": 1,
    "LCA": 2, "TJA": 2, "PA": 2,
    "HP": 3, "DMS": 3, "ALC": 3, "ODA": 3, "APA": 3
}

all_features = list(adas_levels.keys())

print("\nLevel 4 & 5 → Enter 'Self Driving'")
print("Type 'list' to see all features\n")

while True:
    user_input = input("Enter ADAS feature(s): ").strip().upper()

    if user_input == "EXIT":
        print("Exiting program...")
        break

    elif user_input == "LIST":
        print("\nAvailable Features:")
        print(", ".join(all_features))
        continue

    elif user_input == "SELF DRIVING":
        x = input("Restricted or Free: ").strip().lower()
        if x == "restricted":
            print("ADAS Level 4\n")
        elif x == "free":
            print("ADAS Level 5\n")
        else:
            print("Invalid driving type\n")
        continue

    # Handle multiple inputs
    features = [f.strip() for f in user_input.split(",")]

    levels_found = []
    invalid_features = []

    for f in features:
        if f in adas_levels:
            levels_found.append(adas_levels[f])
        else:
            invalid_features.append(f)

    if levels_found:
        print(f"Detected ADAS Level: {max(levels_found)}\n")

    if invalid_features:
        print("Invalid feature(s):", ", ".join(invalid_features))
        print("Type 'list' to see valid features\n")