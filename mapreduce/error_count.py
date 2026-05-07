import csv
from collections import defaultdict
from pathlib import Path

INPUT_FILE = Path("dataset/logs.csv")
OUTPUT_FILE = Path("outputs/server_error_count.txt")


def server_error_count(input_file: Path) -> dict:
    counts = defaultdict(int)

    with input_file.open("r", encoding="utf-8", newline="") as f:
        reader = csv.DictReader(f)

        for row in reader:
            status_code = int(row["status_code"])

            if status_code >= 500:
                service = row["service_name"]
                counts[service] += 1

    return dict(counts)


def save_output(counts: dict, output_file: Path) -> None:
    output_file.parent.mkdir(parents=True, exist_ok=True)

    with output_file.open("w", encoding="utf-8") as f:
        for service, count in sorted(counts.items()):
            f.write(f"{service}\t{count}\n")


if __name__ == "__main__":
    result = server_error_count(INPUT_FILE)
    save_output(result, OUTPUT_FILE)

    print("Server error count by service:")

    for service, count in sorted(result.items()):
        print(f"{service}: {count}")

    print(f"\nOutput saved to {OUTPUT_FILE}")