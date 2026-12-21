
import os

from log_analyser import (
    read_log_file,
    extract_timestamp,
    generate_report
)


print("\n===== LOG ANALYSER =====")

print("\n===== LOG FILTER =====")
print("1. View all logs")
print("2. View ERROR logs")
print("3. View WARNING logs")
print("4. View INFO logs")

choice = input("Enter your choice (1-4): ")


if choice not in ["1", "2", "3", "4"]:
    print("Invalid choice. Please select 1 to 4.")

else:

    try:
        logs = read_log_file()

    except FileNotFoundError:
        print("Error: Log file not found.")

    else:

        error_count = 0
        warning_count = 0
        info_count = 0
        total_valid = 0

        for log in logs:

            timestamp = extract_timestamp(log)

            if timestamp is None:
                print("INVALID TIMESTAMP:", log.strip())
                continue

            total_valid += 1

            if "ERROR" in log:
                error_count += 1

                if choice == "1" or choice == "2":
                    print(
                        "ERROR FOUND:",
                        timestamp,
                        "|",
                        log.strip()
                    )

            elif "WARNING" in log:
                warning_count += 1

                if choice == "1" or choice == "3":
                    print(
                        "WARNING FOUND:",
                        timestamp,
                        "|",
                        log.strip()
                    )

            elif "INFO" in log:
                info_count += 1

                if choice == "1" or choice == "4":
                    print(
                        "INFO FOUND:",
                        timestamp,
                        "|",
                        log.strip()
                    )

        report = generate_report(
            total_valid,
            error_count,
            warning_count,
            info_count
        )

        print(report)

        os.makedirs("reports", exist_ok=True)

        report_path = "reports/analysis_report.txt"

        with open(report_path, "w") as file:
            file.write(report)

        print("Report saved successfully!")
        print("Location:", report_path)
