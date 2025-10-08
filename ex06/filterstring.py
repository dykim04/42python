import sys
from ft_filter import ft_filter


def main():
    """
    Filter words from a string based on length.
    Takes 2 arguments: string and minimum length.
    """
    try:
        # Check if we have exactly 2 arguments
        if len(sys.argv) != 3:
            raise AssertionError("the arguments are bad")

        # Get arguments
        text = sys.argv[1]
        min_length = sys.argv[2]

        # Validate: first must be string, second must be integer
        if not isinstance(text, str):
            raise AssertionError("the arguments are bad")

        # Try to convert second argument to integer
        try:
            min_length = int(min_length)
        except ValueError:
            raise AssertionError("the arguments are bad")

        # Split text into words
        words = text.split()

        # Filter words using ft_filter and lambda
        # Lambda: anonymous function that checks if word length > min_length
        filtered_words = ft_filter(lambda word: len(word) > min_length, words)

        # Print result
        print(filtered_words)

    except AssertionError as e:
        print(f"AssertionError: {e}")


if __name__ == "__main__":
    main()
