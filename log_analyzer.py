# ==========================================
# Log File Analyzer - IT Operations
# ==========================================

import re
import pandas as pd
import matplotlib.pyplot as plt
import logging

# ------------------------------------------
# Logging Configuration
# ------------------------------------------
logging.basicConfig(
    filename="log_analyzer.log",
    level=logging.INFO,
    format="%(asctime)s - %(levelname)s - %(message)s"
)

# ------------------------------------------
# Regex for Apache Log Format
# ------------------------------------------
LOG_PATTERN = re.compile(
    r'(?P<ip>\d+\.\d+\.\d+\.\d+)\s+-\s+-\s+'
    r'\[(?P<timestamp>[^\]]+)\]\s+'
    r'"(?P<method>GET|POST|PUT|DELETE)\s+'
    r'(?P<url>[^ ]+)\s+HTTP/[\d.]+"\s+'
    r'(?P<status>\d{3})\s+'
    r'(?P<size>\d+)'
)

# ------------------------------------------
# Read & Parse Log File
# ------------------------------------------
def parse_log_file(file_path):
    records = []
    invalid_lines = 0

    with open(file_path, "r") as file:
        for line in file:
            match = LOG_PATTERN.search(line)
            if match:
                records.append(match.groupdict())
            else:
                invalid_lines += 1
                logging.warning(f"Invalid log entry skipped: {line.strip()}")

    print(f"Invalid log entries skipped: {invalid_lines}")
    return pd.DataFrame(records)

# ------------------------------------------
# Analyze Logs
# ------------------------------------------
def analyze_logs(df):
    df["status"] = df["status"].astype(int)

    total_requests = len(df)
    error_df = df[df["status"] >= 400]
    total_errors = len(error_df)

    error_counts = error_df["status"].value_counts()
    top_ips = error_df["ip"].value_counts().head(5)

    return total_requests, total_errors, error_counts, top_ips

# ------------------------------------------
# Plot Error Distribution
# ------------------------------------------
def plot_error_distribution(error_counts):
    plt.figure(figsize=(8, 5))
    error_counts.plot(kind="bar")
    plt.title("HTTP Error Distribution")
    plt.xlabel("Error Code")
    plt.ylabel("Frequency")
    plt.grid(True)
    plt.tight_layout()
    plt.savefig("error_distribution.png")
    plt.show()

# ------------------------------------------
# Main Function
# ------------------------------------------
def main():
    log_file = "server_log.txt"

    try:
        logging.info("Log Analyzer Started")

        df = parse_log_file(log_file)

        if df.empty:
            print("No valid log data found.")
            return

        total_requests, total_errors, error_counts, top_ips = analyze_logs(df)

        print("\n========= LOG SUMMARY REPORT =========")
        print(f"Total Requests      : {total_requests}")
        print(f"Total Error Requests: {total_errors}")

        print("\n--- Error Code Frequency ---")
        print(error_counts)

        print("\n--- Top 5 IPs Generating Errors ---")
        print(top_ips)

        plot_error_distribution(error_counts)

        logging.info("Log analysis completed successfully")

    except Exception as e:
        logging.error(f"Program error: {e}")
        print("An error occurred. Check log_analyzer.log")

# ------------------------------------------
# Run Program
# ------------------------------------------
if __name__ == "__main__":
    main()
