from collections import Counter

logs = [
    "192.168.1.1 - 200 OK",
    "192.168.1.2 - 404 Not Found",
    "192.168.1.1 - 200 OK",
    "192.168.1.3 - 404 Not Found",
    "192.168.1.1 - 500 Error"
]

status_count = Counter(log.split(" - ")[1] for log in logs)

print("Log Summary:")

for status, count in status_count.items():
    print(f"{status}: {count}")
