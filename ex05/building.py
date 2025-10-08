import sys
import string


def analyze_text(text):
    """
    Analyzes text and counts different character types.

    Args:
        text: String to analyze

    Returns:
        None (prints results)
    """
    upper_count = 0
    lower_count = 0
    punct_count = 0
    space_count = 0
    digit_count = 0

    # Count each character type
    for char in text:
        if char.isupper():
            upper_count += 1
        elif char.islower():
            lower_count += 1
        elif char in string.punctuation:
            punct_count += 1
        elif char.isspace():
            space_count += 1
        elif char.isdigit():
            digit_count += 1

    # Print results
    print(f"The text contains {len(text)} characters:")
    print(f"{upper_count} upper letters")
    print(f"{lower_count} lower letters")
    print(f"{punct_count} punctuation marks")
    print(f"{space_count} spaces")
    print(f"{digit_count} digits")


def main():
    """
    Main function to handle arguments and run text analysis.
    """
    try:
        # Check number of arguments
        if len(sys.argv) > 2:
            raise AssertionError("more than one argument is provided")
        elif len(sys.argv) == 1:
            # No argument - prompt user
            print("What is the text to count?")
            text = sys.stdin.readline()
        else:
            # One argument provided
            text = sys.argv[1]

        # Analyze the text
        analyze_text(text)

    except AssertionError as e:
        print(f"AssertionError: {e}")


if __name__ == "__main__":
    main()
