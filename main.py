def add(a, b):
    return a + b

def subtract(a, b):
    return a - b

def multiply(a, b):
    return a * b

def divide(a, b):
    return a / b

print("===== Calculator =====")
print("1. Add")
print("2. Subtract")
print("3. Multiply")
print("4. Divide")

number = input("Enter number: ")

num1 = float(input("Enter first number: "))
num2 = float(input("Enter second number: "))

if number == "1":
    print("Result:", add(num1, num2))

elif number == "2":
    print("Result:", subtract(num1, num2))

elif number == "3":
    print("Result:", multiply(num1, num2))

elif number == "4":
    print("Result:", divide(num1, num2))

else:
    print("Invalid number")
    

def km_to_miles(km):
    return km * 0.621371

def miles_to_km(miles):
    return miles * 1.60934

print("\n===== Unit Converter =====")
print("1. KM to Miles")
print("2. Miles to KM")

number = input("Choose: ")

if number == "1":
    km = float(input("Enter KM: "))
    print("Miles:", km_to_miles(km))

elif number == "2":
    miles = float(input("Enter Miles: "))
    print("KM:", miles_to_km(miles))