import random
from datetime import datetime, timedelta

ips = ["192.168.1.10", "10.0.0.5", "172.16.0.2", "192.168.1.25"]
methods = ["GET", "POST"]
status_codes = [200, 200, 200, 404, 403, 500]

with open("server_log.txt", "w") as file:
    for i in range(50000):
        time = datetime.now() - timedelta(seconds=i)
        log = f"{time.strftime('%Y-%m-%d %H:%M:%S')} " \
              f"{random.choice(ips)} " \
              f"{random.choice(methods)} " \
              f"{random.choice(status_codes)}\n"
        file.write(log)

print("✅ 50,000 log entries generated successfully!")
