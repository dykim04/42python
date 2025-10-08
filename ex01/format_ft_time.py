import time
from datetime import datetime

# Get current time in seconds since epoch
current_time = time.time()

# Format with commas and scientific notation
formatted_time = f"{current_time:,.4f}"
scientific_time = f"{current_time:.2e}"

# Get current date formatted as "Oct 21 2022"
current_date = datetime.now().strftime("%b %d %Y")

# Print the output
print(f"Seconds since January 1, 1970: {formatted_time} or {scientific_time} in scientific notation")
print(current_date)
