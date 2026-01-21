import re
import pandas as pd
import matplotlib.pyplot as plt
from collections import Counter

# -------------------------------
# REGEX FOR LOG FORMAT
# -------------------------------
LOG_PATTERN = re.compile(
    r"(?P<timestamp>\d{4}-\d{2}-\d{2} \d{2}:\d{2}:\d{2})\s+"
    r"(?P<ip>\d+\.\d+\.\d+\.\d+)\s+"
    r"(?P<method>GET|POST)\s+"
    r"(?P<status>\d{3})"
)

# -------------------------------
# PARSE LOG FILE
# -------------------------------
def parse_logs(file_path):
    records = []

    with open(file_path, "r") as file:
        for line in file:
            match = LOG_PATTERN.search(line)
            if match:
                records.append(match.groupdict())

    return pd.DataFrame(records)

# -------------------------------
# ANALYSIS
# -------------------------------
def analyze_logs(df):
    df["status"] = df["status"].astype(int)

    total_requests = len(df)
    error_df = df[df["status"] >= 400]
    total_errors = len(error_df)

    error_counts = error_df["status"].value_counts()
    top_ips = error_df["ip"].value_counts().head(5)

    return total_requests, total_errors, error_counts, top_ips

# -------------------------------
# CREATE CHARTS
# -------------------------------
def create_charts(error_counts):
    # Bar Chart
    plt.figure(figsize=(8, 5))
    error_counts.plot(kind="bar", color="tomato")
    plt.title("HTTP Error Distribution")
    plt.xlabel("Error Code")
    plt.ylabel("Frequency")
    plt.grid(axis="y")
    plt.tight_layout()
    plt.savefig("error_bar.png")
    plt.close()

    # Pie Chart
    plt.figure(figsize=(6, 6))
    error_counts.plot(
        kind="pie",
        autopct="%1.1f%%",
        startangle=90
    )
    plt.title("Error Distribution (%)")
    plt.ylabel("")
    plt.tight_layout()
    plt.savefig("error_pie.png")
    plt.close()

# -------------------------------
# HTML DASHBOARD
# -------------------------------
def generate_html(total, errors, error_counts, top_ips):
    html = f"""
<!DOCTYPE html>
<html>
<head>
    <title>Log Analysis Dashboard</title>
    <style>
        body {{
            font-family: 'Segoe UI', sans-serif;
            background: linear-gradient(to right, #667eea, #764ba2);
            margin: 0;
            padding: 20px;
            color: #333;
        }}

        h1 {{
            text-align: center;
            color: white;
            margin-bottom: 30px;
        }}

        .container {{
            display: flex;
            flex-wrap: wrap;
            justify-content: center;
            gap: 20px;
        }}

        .card {{
            background: white;
            width: 280px;
            padding: 20px;
            border-radius: 15px;
            box-shadow: 0px 6px 15px rgba(0,0,0,0.2);
            text-align: center;
            transition: transform 0.2s;
        }}

        .card:hover {{
            transform: scale(1.05);
        }}

        .blue {{ background: linear-gradient(135deg, #74ebd5, #ACB6E5); }}
        .red {{ background: linear-gradient(135deg, #ff758c, #ff7eb3); }}
        .green {{ background: linear-gradient(135deg, #43cea2, #185a9d); }}

        .card h2 {{
            color: white;
            font-size: 28px;
        }}

        .card h3 {{
            color: white;
        }}

        .section {{
            background: white;
            margin: 30px auto;
            padding: 25px;
            width: 85%;
            border-radius: 15px;
            box-shadow: 0px 6px 15px rgba(0,0,0,0.2);
        }}

        img {{
            width: 100%;
            border-radius: 10px;
        }}

        ul {{
            text-align: left;
            font-size: 16px;
        }}
    </style>
</head>

<body>

<h1>📊 Log Analysis Dashboard</h1>

<div class="container">
    <div class="card blue">
        <h3>Total Requests</h3>
        <h2>{total}</h2>
    </div>

    <div class="card red">
        <h3>Total Errors</h3>
        <h2>{errors}</h2>
    </div>

    <div class="card green">
        <h3>Unique Error IPs</h3>
        <h2>{len(top_ips)}</h2>
    </div>
</div>

<div class="section">
    <h2>📈 Error Distribution (Bar Chart)</h2>
    <img src="error_bar.png">
</div>

<div class="section">
    <h2>📊 Error Distribution (Pie Chart)</h2>
    <img src="error_pie.png">
</div>

<div class="section">
    <h2>🌐 Top 5 IPs Generating Errors</h2>
    <ul>
        {''.join(f"<li>{ip} → {count} errors</li>" for ip, count in top_ips.items())}
    </ul>
</div>

</body>
</html>
"""

    with open("log_report.html", "w", encoding="utf-8") as f:
        f.write(html)

# -------------------------------
# MAIN
# -------------------------------
def main():
    df = parse_logs("server_log.txt")

    if df.empty:
        print("❌ No valid log entries found.")
        return

    total, errors, error_counts, top_ips = analyze_logs(df)

    create_charts(error_counts)
    generate_html(total, errors, error_counts, top_ips)

    print("\n✅ Log Analysis Completed Successfully!")
    print("📄 Open log_report.html")

if __name__ == "__main__":
    main()
