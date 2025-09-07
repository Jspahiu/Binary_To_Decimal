while True: # to allow multiple conversions until the user decides to exit
    binary_form = input("Enter your Binary: ") # get binary input from user
    if binary_form.lower() == 'exit': # allow user to exit the loop
        break
    try: # to catch invalid binary input if it happens
        decimal_form = int(binary_form, 2) # convert binary to decimal
        print(f"Decimal: {decimal_form}") # display the decimal result
    except ValueError: # if the input is not a valid binary number
        print("Invalid binary number. Please try again.")