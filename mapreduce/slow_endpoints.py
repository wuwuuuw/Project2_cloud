import csv
from collections import defaultdict
from pathlib import Path

INPUT_FILE = Path("dataset/logs.csv")
OUTPUT_FILE = Path("outputs/top10_slow_endpoints.txt")


def top10_slow_endpoints(input_file: Path) -> list[tuple[str, int]]:
    counts = defaultdict(int)

    with input_file.open("r", encoding="utf-8", newline="") as f:
        reader = csv.DictReader(f)

        for row in reader:
            response_time = int(row["response_time_ms"])

            if response_time > 800:
                key = f'{row["service_name"]},{row["endpoint"]}'
                counts[key] += 1

    return sorted(counts.items(), key=lambda item: item[1], reverse=True)[:10]


def save_output(results: list[tuple[str, int]], output_file: Path) -> None:
    output_file.parent.mkdir(parents=True, exist_ok=True)

    with output_file.open("w", encoding="utf-8") as f:
        for endpoint, count in results:
            f.write(f"{endpoint}\t{count}\n")


if __name__ == "__main__":
    result = top10_slow_endpoints(INPUT_FILE)
    save_output(result, OUTPUT_FILE)

    print("Top 10 slow endpoints:")
    for endpoint, count in result:
        print(f"{endpoint}: {count}")

    print(f"\nOutput saved to {OUTPUT_FILE}")