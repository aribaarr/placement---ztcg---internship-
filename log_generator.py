import random
from datetime import datetime

# Synthetic logs - all fake data, no real secrets
users = ["user_101", "user_202", "user_303"]
ips = ["192.168.1.10", "10.0.0.5", "172.16.0.20"]
events = ["LOGIN_SUCCESS", "LOGIN_FAILED", "IDOR_ATTEMPT", "ACCESS_DENIED"]

with open("synthetic_logs.txt", "w") as f:
    for i in range(50):
        log = f"{datetime.now()} | user={random.choice(users)} | ip={random.choice(ips)} | event={random.choice(events)} | status=synthetic"
        f.write(log + "\n")

print("50 synthetic logs generated in synthetic_logs.txt")
