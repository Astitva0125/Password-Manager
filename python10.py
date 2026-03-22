# PYTHON COMPOUND INTEREST CALCULATOR

principle = 0
rate = 0
time = 0

while principle <= 0:
    principle = float(input("Enter a principle amount: "))
    if principle <= 0:
        print(f"Principle amount can't be 0 or negative.")

while rate <= 0:
    rate = float(input("Enter a interest rate amount: "))
    if rate <= 0:
        print(f"Interest rate can't be 0 or negative.")

while time <= 0:
    time = float(input("Enter the time in years: "))
    if time <= 0:
        print(f"Time can't be 0 or negative.")

total = principle * pow((1 + rate / 100), time)
print(f"Balance after {time} year/s: {total:.2f}")