import math

def compute_hypotenuse(a, b):
    return math.sqrt(a*a + b*b)

def compute_leg(c, known_leg):
    if c <= known_leg:
        raise ValueError("Hypotenuse must be larger than the leg")
    return math.sqrt(c*c - known_leg*known_leg)

print("                  Pythagorean Theorem Tool                  ")
print("------------------------------------------------------------")

print("\n1. Compute hypotenuse (given legs a and b)")
print("2. Compute missing leg (given hypotenuse c and one leg)")

choice = input("\nEnter your choice: ")

try:
    if choice == "1":
        a = float(input("Enter leg a: "))
        b = float(input("Enter leg b: "))
        c = compute_hypotenuse(a, b)
        print(f"Result: Hypotenuse c = {c}")

    elif choice == "2":
        c = float(input("Enter hypotenuse c: "))
        known = float(input("Enter known leg: "))
        missing = compute_leg(c, known)
        print(f"Result: Missing leg = {missing}")

    else:
        print("Invalid choice! Please run again.")

except ValueError as ve:
    print("Error:", ve)
