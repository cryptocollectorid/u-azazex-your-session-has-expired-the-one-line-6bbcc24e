#!/usr/bin/env python3
"""Write one funny, painful expired-session notice to /output/entry.txt."""

import os

LINE = "Your session expired mid-sentence, so your brilliant idea is gone forever \u2014 please log in again and write it worse."


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
