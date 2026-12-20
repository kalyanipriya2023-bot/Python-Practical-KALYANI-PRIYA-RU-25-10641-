from collections import Counter
from datetime import datetime
from pathlib import Path

BASE_DIR = Path(__file__).parent
LOG_FILE = BASE_DIR / "server.log"
REPORT_FILE = BASE_DIR / "report.txt"
AUDIT_FILE = BASE_DIR / "audit.txt"


def analyze_logs() -> None:
    with open(LOG_FILE, "r", encoding="utf-8") as f:
        lines = f.readlines()

    total_lines = len(lines)
    total_chars = sum(len(line) for line in lines)
    words = []
    levels = Counter()

    for line in lines:
        tokens = line.strip().split()
        words.extend(w.lower().strip(".,:[]") for w in tokens)
        for lvl in ("INFO", "WARNING", "ERROR"):
            if f" {lvl} " in line:
                levels[lvl] += 1

    top_5 = Counter(w for w in words if len(w) > 3).most_common(5)

    report = (
        f"Total Lines: {total_lines}\n"
        f"Total Words: {len(words)}\n"
        f"Total Characters: {total_chars}\n"
        f"Severity Counts: {dict(levels)}\n"
        f"Top 5 Words: {top_5}\n"
    )

    with open(REPORT_FILE, "w", encoding="utf-8") as rf:
        rf.write(report)

    with open(AUDIT_FILE, "a", encoding="utf-8") as af:
        af.write(f"{datetime.now().isoformat()} - Analyzed {LOG_FILE.name}\n")

    print(report)


if __name__ == "__main__":
    analyze_logs()