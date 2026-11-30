# Purpose: Test the Fraction class by creating two fraction objects and demonstrating their methods

# Import Fraction class
from fraction import Fraction

def main():

    # Create two Fraction objects
    fraction1 = Fraction(1, 2)
    fraction2 = Fraction(3, 4)

    # Display fractions
    print("Fraction 1:", fraction1)
    print("Fraction 2:", fraction2)

    # Test add
    print("\nAddition:", fraction1 + fraction2)

    # Test sub
    print("Subtraction:", fraction1 - fraction2)

    # Test equal
    print("Equal:", fraction1 == fraction2)

    # Test not equal
    print("Not Equal:", fraction1 != fraction2)

    # Test less than
    print("Less than:", fraction1 < fraction2)

    # Test le
    print("Less than or equal:", fraction1 <= fraction2)

    # Test greater than
    print("Greater than:", fraction1 > fraction2)

    # Test ge
    print("Greater than or equal:", fraction1 >= fraction2)

    # Test float
    print("Fraction 1 as float:", float(fraction1))
    print("Fraction 2 as float:", float(fraction2))

if __name__ == "__main__":
    main()