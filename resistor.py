def get_color_value(color):
    colors = {
        'black': 0, 'brown': 1, 'red': 2, 'orange': 3, 'yellow': 4,
        'green': 5, 'blue': 6, 'violet': 7, 'gray': 8, 'white': 9
    }
    return colors.get(color.lower(), -1)

def get_multiplier(color):
    multipliers = {
        'black': 1, 'brown': 10, 'red': 100, 'orange': 1000, 'yellow': 10000,
        'green': 100000, 'blue': 1000000, 'gold': 0.1, 'silver': 0.01
    }
    return multipliers.get(color.lower(), None)

def get_tolerance(color):
    tolerances = {
        'brown': 1, 'red': 2, 'green': 0.5, 'blue': 0.25, 'violet': 0.1,
        'gold': 5, 'silver': 10
    }
    return tolerances.get(color.lower(), None)

print("--- 4-BAND RESISTOR CALCULATOR ---")
print("Valid Colors: Black, Brown, Red, Orange, Yellow, Green, Blue, Violet, Gray, White, Gold, Silver")

try:
    b1 = input("Enter Band 1 Color: ").strip()
    b2 = input("Enter Band 2 Color: ").strip()
    b3 = input("Enter Multiplier Color: ").strip()
    b4 = input("Enter Tolerance Color (Gold/Silver): ").strip()

    digit1 = get_color_value(b1)
    digit2 = get_color_value(b2)
    multiplier = get_multiplier(b3)
    tolerance = get_tolerance(b4)

    if digit1 != -1 and digit2 != -1 and multiplier is not None and tolerance is not None:
        resistance_ohms = ((digit1 * 10) + digit2) * multiplier
        
        # Convert to kOhms or MOhms for better readability
        if resistance_ohms >= 1000000:
            print(f"\nResistance: {resistance_ohms/1000000:.2f} MΩ ±{tolerance}%")
        elif resistance_ohms >= 1000:
            print(f"\nResistance: {resistance_ohms/1000:.2f} kΩ ±{tolerance}%")
        else:
            print(f"\nResistance: {resistance_ohms} Ω ±{tolerance}%")
    else:
        print("\nError: Invalid color entered. Please check spelling.")

except Exception as e:
    print(f"An error occurred: {e}")