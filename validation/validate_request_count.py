import csv
from collections import Counter
from pathlib import Path

INPUT_FILE = Path("dataset/logs.csv")
OUTPUT_FILE = Path("outputs/request_count_by_service.txt")


def load_program_output(output_file: Path) -> dict:
    result = {}

    with output_file.open("r", encoding="utf-8") as f:
        for line in f:
            service, count = line.strip().split("\t")
            result[service] = int(count)

    return result


def manual_count_from_dataset(input_file: Path) -> dict:
    counter = Counter()

    with input_file.open("r", encoding="utf-8", newline="") as f:
        reader = csv.DictReader(f)

        for row in reader:
            counter[row["service_name"]] += 1

    return dict(counter)


if __name__ == "__main__":
    manual_result = manual_count_from_dataset(INPUT_FILE)
    program_result = load_program_output(OUTPUT_FILE)

    print("Validation result for request count by service:")

    all_passed = True

    for service in sorted(manual_result):
        manual_count = manual_result[service]
        program_count = program_result.get(service)

        passed = manual_count == program_count

        if not passed:
            all_passed = False

        print(
            f"{service}: manual={manual_count}, "
            f"program={program_count}, passed={passed}"
        )

    print("\nFinal validation:", "PASSED" if all_passed else "FAILED")