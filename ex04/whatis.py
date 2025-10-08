import sys

# Check number of arguments (sys.argv[0] is the script name)
# We want exactly 1 argument after the script name
if len(sys.argv) == 1:
    # No argument provided - do nothing
    pass
elif len(sys.argv) > 2:
    # More than one argument
    print("AssertionError: more than one argument is provided")
else:
    # Exactly one argument
    try:
        # Try to convert to integer
        number = int(sys.argv[1])

        # Check if even or odd
        if number % 2 == 0:
            print("I'm Even.")
        else:
            print("I'm Odd.")

    except ValueError:
        # Not a valid integer
        print("AssertionError: argument is not an integer")
