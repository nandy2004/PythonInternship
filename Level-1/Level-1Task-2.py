def convert_temperature(value, unit):
    if unit.lower() == "c":
        return (value * 9/5) + 32  # Celsius to Fahrenheit
    elif unit.lower() == "f":
        return (value - 32) * 5/9  # Fahrenheit to Celsius
    else:
        return "Invalid unit"

# Example usage
temp = float(input("Enter the temperature value: "))
unit = input("Enter the unit (C for Celsius, F for Fahrenheit): ")
converted = convert_temperature(temp, unit)

if isinstance(converted, str):
    print(converted)
else:
    print(f"Converted temperature: {converted}")
