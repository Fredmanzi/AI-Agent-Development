#python  weight converter

weight = float(input("Enter your weight: "))
unit = input("Kilogram or pound? (K or L): ")

if unit == "K":
    weight = weight * 2.205
    unit = "Lbs."
elif unit == "L":
    weight = weight / 2.205
    unit = "Kgs."
else:
    print(f"{unit} was not supported.")
print(f"Your weight is :{round(weight)} {unit}")