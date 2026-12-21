"""Compare v1 and v2 logs: answers over 40 words and answers marked Y.

Run after you have marked answered_from_facts (Y or N) in both CSV files.
"""
import csv
import sys


def stats(path):
    with open(path, newline="", encoding="utf-8") as f:
        rows = list(csv.DictReader(f))
    marks = [r["answered_from_facts"].strip().upper() for r in rows]
    if any(m not in ("Y", "N") for m in marks):
        sys.exit(f"{path}: mark every answered_from_facts cell as Y or N first.")
    over_40 = sum(1 for r in rows if len(r["answer"].split()) > 40)
    return len(rows), over_40, marks.count("Y")


def main():
    v1, v2 = stats("helpdesk_v1_log.csv"), stats("helpdesk_v2_log.csv")
    print(f"{'Version':<10}{'Questions':<12}{'Answers over 40 words':<24}{'Answers marked Y':<18}")
    print("-" * 64)
    for name, (n, over, y) in (("v1", v1), ("v2", v2)):
        print(f"{name:<10}{n:<12}{over:<24}{y:<18}")


if __name__ == "__main__":
    main()
