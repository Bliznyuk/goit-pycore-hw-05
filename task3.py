import pathlib
import sys
from collections import Counter


def parse_log_line(line: str) -> dict | None:
    """
    Parse a single log line into its components.
    Returns None if the line format is invalid.
    """
    try:
        log_date, log_time, log_level, log_message = line.split(maxsplit=3)
        return {
            "date": log_date,
            "time": log_time,
            "level": log_level,
            "message": log_message.strip(),
        }

    except ValueError:
        # Handle malformed log lines gracefully
        return None


def load_logs(file_path: str) -> list[dict]:
    """
    Load logs from the specified file and parse each valid line.
    Invalid or malformed lines are skipped.
    """
    valid_logs = []
    with open(file_path, "r") as logs_file:
        for line in logs_file:
            log_record = parse_log_line(line)
            # None skipped
            if log_record:
                valid_logs.append(log_record)
    return valid_logs


def filter_logs_by_level(logs: list[dict], level: str) -> list:
    """
    Filter logs by a specific log level (case-insensitive).
    """
    return list(filter(lambda log_obj: log_obj["level"].upper() == level.upper(), logs))


def count_logs_by_level(logs: list[dict]) -> dict:
    """
    Count how many logs exist for each log level.
    """
    return Counter([log["level"] for log in logs])


def display_log_counts(counts: dict):
    """
    Display a formatted table showing how many logs exist per level.
    """

    FIRST_COLUMN = "Рівень логування"
    FIRST_COLUMN_LEN = len(FIRST_COLUMN)

    print(f"{FIRST_COLUMN} | Кількість")
    print(f"{'-' * FIRST_COLUMN_LEN}-|----------")

    for count_key in counts:
        count_key_len = len(count_key)
        print(
            f"{count_key}{' ' * (FIRST_COLUMN_LEN - count_key_len)} | {counts[count_key]}"
        )


def display_logs_by_level(logs: list[dict], level: str):
    """
    Print all log messages for a specific log level.
    """
    logs_by_level = filter_logs_by_level(logs, level)

    print(f"Деталі логів для рівня '{level.upper()}':")
    for log in logs_by_level:
        print(f"{log['date']} {log['time']} - {log['message']}")


if __name__ == "__main__":
    # If user didn't enter the file path, then exit and tell how to use the program
    if len(sys.argv) < 2:
        print(
            f"Приклад використання: python3 {sys.argv[0]} <шлях_до_файлу> [рівень_логування]"
        )
        sys.exit(1)

    # Check if the file exists
    path_obj = pathlib.Path(sys.argv[1])
    if not path_obj.exists() or not path_obj.is_file():
        print(f'Вказане ім\'я "{sys.argv[1]}" файлу не існує.')
        sys.exit(1)

    # Load logs and count them by level
    logs = load_logs(sys.argv[1])
    counted_levels = count_logs_by_level(logs)

    # Print all log level counts in a table
    display_log_counts(counted_levels)

    # If user didn't enter the log level, then just exit
    if len(sys.argv) < 3:
        sys.exit(0)

    # Add a new line between log counts and logs by level
    print()

    # Print all logs filtered by level
    display_logs_by_level(logs, sys.argv[2])
