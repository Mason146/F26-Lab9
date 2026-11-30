from complexnumber import ComplexNumber

def main():

    # Create two complexnumber objects
    c1 = ComplexNumber(5, 7)
    c2 = ComplexNumber(2, 3)

    # Display original complex numbers
    print("First complex number:", c1)
    print("Second complex number:", c2)

    # Test subtract
    c3 = c1 - c2
    print("Subtraction result:", c3)

if __name__ == "__main__":
    main()