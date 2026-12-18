"""Сложить несколько длительностей в терминале."""

import argparse
import re

DURATION = re.compile(r"[0-9]+(?::[0-9]{2}){1,2}")


def parse_duration(text: str) -> int:
    if not DURATION.fullmatch(text):
        raise argparse.ArgumentTypeError("Используйте формат ММ:СС или ЧЧ:ММ:СС.")
    parts = [int(part) for part in text.split(":")]
    if any(part >= 60 for part in parts[1:]):
        raise argparse.ArgumentTypeError("После двоеточия допустимы значения от 00 до 59.")

    seconds = 0
    for part in parts:
        seconds = seconds * 60 + part
    return seconds


def main() -> None:
    parser = argparse.ArgumentParser(description="Сумма длительностей")
    parser.add_argument("durations", nargs="+", type=parse_duration, metavar="ИНТЕРВАЛ")
    args = parser.parse_args()
    hours, remainder = divmod(sum(args.durations), 3600)
    minutes, seconds = divmod(remainder, 60)
    print(f"{hours:02d}:{minutes:02d}:{seconds:02d}")


if __name__ == "__main__":
    main()
