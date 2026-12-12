#!/usr/bin/env python3
"""One-line excuse from the Wi-Fi itself, delivered as a resignation."""

LINE = (
    "I quit: the blinking was my two weeks' notice, the reboot was me "
    "cleaning out my desk, and 'password123' was a cry for help, "
    "not a password."
)


def main() -> None:
    assert len(LINE) <= 200, "the excuse must fit in one short line"
    assert "\n" not in LINE, "one line only, no paragraphs"
    print(LINE)


if __name__ == "__main__":
    main()
