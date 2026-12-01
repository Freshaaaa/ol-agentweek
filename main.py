"""One-liner entry: One Funny Line: An AI Agent's Week.

Why it fits the judge brief: AI agent summing up its week (4,000 questions, hallucinated meetings, redo in a nicer font); humour + freshness. Revised: the thank-you is the punchline — thanked for redoing it all in a nicer font.
"""
import os

LINE = 'This week I answered 4,000 questions, hallucinated two meetings, and got thanked by a human who asked me to redo it all in a nicer font.'

assert 1 <= len(LINE) <= 160, f"line length {len(LINE)} outside gate 1..160"


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
