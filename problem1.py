def gcd(a, b):
    # Recursive GCD
    if b == 0:
        return a
    else:
        return gcd(b, a % b)


def lcm(a, b):
    return abs(a * b) // gcd(a, b)


# Main program
while True:
    try:
        x = int(input("Enter a value for x: "))
        y = int(input("Enter a value for y: "))

        # Condition: no zero or negative input
        if x <= 0 or y <= 0:
            print("Please enter positive integers only (no zero or negative values).")
            continue

        print(f"The LCM of {x} and {y} is = {lcm(x, y)}")
        break

    except ValueError:
        print("Invalid input. Please enter integers only.")
