import json
from collections import Counter
from datetime import datetime

class LogAnalyzer:
    def __init__(self, file_path: str):
        self.file_path = file_path
        self.logs = self.load_logs()

    def load_logs(self):
        with open(self.file_path, "r") as f:
            return json.load(f)

    def top_errors(self, limit=5):
        errors = [log["message"] for log in self.logs if log["level"] == "ERROR"]
        count = Counter(errors)
        return count.most_common(limit)

    def latency_stats(self):
        latencies = [log["latency_ms"] for log in self.logs if "latency_ms" in log]
        if not latencies:
            return None
        return {
            "min": min(latencies),
            "avg": sum(latencies) / len(latencies),
            "max": max(latencies)
        }

    def hourly_spikes(self):
        buckets = Counter()
        for log in self.logs:
            ts = datetime.fromisoformat(log["timestamp"])
            hour = ts.replace(minute=0, second=0, microsecond=0)
            buckets[hour] += 1
        return buckets.most_common(5)


if __name__ == "__main__":
    analyzer = LogAnalyzer("data/sample_logs.json")

    print("\n=== TOP ERRORS ===")
    for err, count in analyzer.top_errors():
        print(f"{err} — {count}x")

    print("\n=== LATENCY STATS ===")
    print(analyzer.latency_stats())

    print("\n=== TRAFFIC SPIKES (hourly) ===")
    for hour, count in analyzer.hourly_spikes():
        print(f"{hour}: {count} logs")
