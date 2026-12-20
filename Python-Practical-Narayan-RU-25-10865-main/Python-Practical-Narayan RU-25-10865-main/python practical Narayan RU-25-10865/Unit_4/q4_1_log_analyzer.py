# Name: Piyush Kumar | Roll No: RU-25-10964 | Unit: 4 | Question: 4.1
from collections import Counter
from datetime import datetime

sample_logs = [
    "2026-12-18 10:00:01 INFO Server started",
    "2026-12-18 10:01:12 INFO User login success",
    "2026-12-18 10:02:05 WARNING High memory usage",
    "2026-12-18 10:03:40 ERROR Database connection failed",
    "2026-12-18 10:04:11 INFO Retrying database connection",
    "2026-12-18 10:05:00 INFO Database connected",
    "2026-12-18 10:06:22 WARNING Slow response detected",
    "2026-12-18 10:07:10 INFO Cache cleared",
    "2026-12-18 10:08:45 ERROR Timeout on API request",
    "2026-12-18 10:09:30 INFO Request retried successfully",
    "2026-12-18 10:10:02 INFO User logout",
    "2026-12-18 10:11:19 WARNING Disk space low",
    "2026-12-18 10:12:00 INFO Backup started",
    "2026-12-18 10:13:55 INFO Backup completed",
    "2026-12-18 10:14:21 ERROR File not found",
    "2026-12-18 10:15:10 INFO User login success",
    "2026-12-18 10:16:08 WARNING CPU usage high",
    "2026-12-18 10:17:44 INFO Health check passed",
    "2026-12-18 10:18:30 INFO API request served",
    "2026-12-18 10:19:59 INFO Server running normally",
]

with open("server.log", "w") as f:
    f.write("\n".join(sample_logs) + "\n")

with open("server.log", "r") as f:
    lines = f.readlines()

text = "".join(lines)
words = text.lower().split()
levels = {"INFO": 0, "WARNING": 0, "ERROR": 0}
for line in lines:
    for lvl in levels:
        if lvl in line:
            levels[lvl] += 1

top_words = Counter(words).most_common(5)
report = (
    f"Lines: {len(lines)}\nWords: {len(words)}\nChars: {len(text)}\n"
    f"Levels: {levels}\nTop 5 Words: {top_words}\n"
)

with open("report.txt", "w") as f:
    f.write(report)

with open("audit.txt", "a") as f:
    f.write(f"Report generated at {datetime.now()}\n")

print(report)
