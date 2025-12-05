def count_log_levels(filepath):
    """Count occurences of each log level in a file."""

    counts = {"ERROR": 0, "WARN": 0, "INFO": 0}

    try:
        with open(filepath, "r") as file:
            for line in file:
                line_upper = line.upper()
                if "ERROR" in line_upper:
                    counts["ERROR"] += 1
                elif "WARN" in line_upper:
                    counts["WARN"] += 1
                elif "INFO" in line_upper:
                    counts["INFO"] += 1
    except FileNotFoundError:
        return None

    return counts
