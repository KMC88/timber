"""Command-line interface for Timber."""

import sys
from timber.parser import count_log_levels

def main():
    """Main entry point for the CLI."""

    if len(sys.argv) < 2 or sys.argv[1] in ['--help', '-h']:
        print("Timber v0.1.0 - Log Parser and Analyser")
        print()
        print("Usage: timber <logfile>")
        print()
        print("Examples:")
        print(" timber sample.log")
        print(" timber /var/log/app.log")
        return 0

    logfile = sys.argv[1]
    counts = count_log_levels(logfile)

    if counts is None:
        print(f"Error: File '{logfile}' not found")
        return 1

    print(f"Log level summary for {logfile}:")
    print(f" ERROR: {counts['ERROR']}")
    print(f" WARN: {counts['WARN']}")
    print(f" INFO: {counts['INFO']}")

    return 0



if __name__ == "__main__":
    sys.exit(main())
