import csv
from collections import defaultdict
from pathlib import Path

# File paths
INPUT_FILE = Path("dataset/logs.csv")
OUTPUT_FILE = Path("outputs/request_count_by_service.txt")


def request_count_by_service(input_file: Path) -> dict:
    # Count total requests for each service
    counts = defaultdict(int)

    with input_file.open("r", encoding="utf-8", newline="") as f:
        reader = csv.DictReader(f)

        for row in reader:
            service = row["service_name"]
            counts[service] += 1

    return dict(counts)


def save_output(counts: dict, output_file: Path) -> None:
    # Create output directory if not exists
    output_file.parent.mkdir(parents=True, exist_ok=True)

    # Write sorted results to file
    with output_file.open("w", encoding="utf-8") as f:
        for service, count in sorted(counts.items()):
            f.write(f"{service}\t{count}\n")


if __name__ == "__main__":
    # Count requests and save result
    result = request_count_by_service(INPUT_FILE)
    save_output(result, OUTPUT_FILE)

    # Print result
    print("Request count by service:")
    for service, count in sorted(result.items()):
        print(f"{service}: {count}")

    print(f"\nOutput saved to {OUTPUT_FILE}")