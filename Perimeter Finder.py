import math

def calculate_circle_perimeter(radius):
    """
    Calculate the perimeter of a circle given its radius.

    Formula: Perimeter = 2 * π * radius
    """
    if radius < 0:
        return "Radius cannot be negative."
    perimeter = 2 * math.pi * radius
    return perimeter

if __name__ == "__main__":
    try:
        radius = float(input("Enter the radius of the circle: "))

        perimeter = calculate_circle_perimeter(radius)

        if isinstance(perimeter, str):
            print(perimeter)
        else:
            print(f"The perimeter (circumference) of the circle with radius {radius} is: {perimeter:.2f}")

    except ValueError:
        print("Invalid input. Please enter a valid number for the radius.")