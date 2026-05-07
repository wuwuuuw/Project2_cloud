import csv
import time
from collections import defaultdict
from pathlib import Path

import ray

INPUT_FILE = Path("dataset/logs.csv")
OUTPUT_FILE = Path("outputs/degraded_services.txt")


def load_logs_by_service(input_file: Path) -> dict:
    services = defaultdict(list)

    with input_file.open("r", encoding="utf-8", newline="") as f:
        reader = csv.DictReader(f)

        for row in reader:
            services[row["service_name"]].append(row)

    return dict(services)


@ray.remote
def analyse_service(service_name: str, rows: list[dict]) -> tuple[str, list[str]]:
    total_requests = len(rows)

    slow_requests = 0
    server_errors = 0
    timeout_errors = 0

    for row in rows:
        response_time = int(row["response_time_ms"])
        status_code = int(row["status_code"])
        error_type = row["error_type"]

        if response_time > 800:
            slow_requests += 1

        if status_code >= 500:
            server_errors += 1

        if error_type == "Timeout":
            timeout_errors += 1

    slow_rate = slow_requests / total_requests if total_requests else 0
    error_rate = server_errors / total_requests if total_requests else 0

    reasons = []

    if slow_rate > 0.20:
        reasons.append("high slow request rate")

    if error_rate > 0.10:
        reasons.append("high server error rate")

    if timeout_errors >= 5:
        reasons.append("repeated timeout errors")

    return service_name, reasons


def save_output(results: list[tuple[str, list[str]]], output_file: Path) -> None:
    output_file.parent.mkdir(parents=True, exist_ok=True)

    with output_file.open("w", encoding="utf-8") as f:
        for service_name, reasons in sorted(results):
            if reasons:
                f.write(f"{service_name},{'; '.join(reasons)}\n")


if __name__ == "__main__":
    start_time = time.time()

    ray.init(ignore_reinit_error=True)

    logs_by_service = load_logs_by_service(INPUT_FILE)

    tasks = [
        analyse_service.remote(service_name, rows)
        for service_name, rows in logs_by_service.items()
    ]

    results = ray.get(tasks)

    save_output(results, OUTPUT_FILE)

    end_time = time.time()

    print("Degraded services:")
    for service_name, reasons in sorted(results):
        if reasons:
            print(f"{service_name}: {'; '.join(reasons)}")

    print(f"\nOutput saved to {OUTPUT_FILE}")
    print(f"Runtime: {end_time - start_time:.4f} seconds")

    ray.shutdown()