import csv
from collections import defaultdict
from pathlib import Path

# Define input and output file paths using Path for cross-platform compatibility
INPUT_FILE = Path("dataset/logs.csv")
OUTPUT_FILE = Path("outputs/server_error_count.txt")


def server_error_count(input_file: Path) -> dict:
    """
    Count the number of 5xx server errors for each service from the CSV log file.

    Args:
        input_file: Path object pointing to the input CSV log file

    Returns:
        Dictionary with service names as keys and error counts as values
    """
    # Initialize a default dictionary to count errors per service (default value = 0)
    counts = defaultdict(int)

    # Open and read the CSV log file with UTF-8 encoding
    with input_file.open("r", encoding="utf-8", newline="") as f:
        # Create a CSV reader that maps rows to dictionaries using header names
        reader = csv.DictReader(f)

        # Iterate over each row in the CSV file
        for row in reader:
            # Convert status code from string to integer
            status_code = int(row["status_code"])

            # Check if the status code is a server error (500 or higher)
            if status_code >= 500:
                service = row["service_name"]
                counts[service] += 1

    # Convert defaultdict to regular dictionary before returning
    return dict(counts)


def save_output(counts: dict, output_file: Path) -> None:
    """
    Save the service error count results to a text file.

    Args:
        counts: Dictionary containing service names and their error counts
        output_file: Path object for the output text file
    """
    # Create output directory if it does not exist (including parent directories)
    output_file.parent.mkdir(parents=True, exist_ok=True)

    # Write results to the output file with UTF-8 encoding
    with output_file.open("w", encoding="utf-8") as f:
        # Iterate over sorted service names and write each entry
        for service, count in sorted(counts.items()):
            f.write(f"{service}\t{count}\n")


if __name__ == "__main__":
    # Execute the main logic to count server errors
    result = server_error_count(INPUT_FILE)
    # Save the results to the output file
    save_output(result, OUTPUT_FILE)

    # Print results to the console for immediate visibility
    print("Server error count by service:")

    for service, count in sorted(result.items()):
        print(f"{service}: {count}")

    # Notify user that output file has been generated
    print(f"\nOutput saved to {OUTPUT_FILE}")