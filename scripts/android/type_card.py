"""Types one part of the payment provider's TEST card into the focused field, without the agent
ever seeing the card. The card comes from the TEST_CARD secret ("number|MM/YY|CVV"), which the
workflow passes only to personas with "pays": true in personas.json.

Usage: python3 scripts/android/type_card.py number|expiry|month|year|year4|cvv

The action log gets a placeholder, never the digits."""
import os
import subprocess
import sys

PARTS = ("number", "expiry", "month", "year", "year4", "cvv")


def card_part(card, part):
    number, expiry, cvv = (s.strip() for s in card.split("|"))
    month, year = (s.strip() for s in expiry.split("/"))
    year = year[-2:]
    return {
        "number": number.replace(" ", ""),
        "expiry": f"{month}/{year}",
        "month": month,
        "year": year,
        "year4": f"20{year}",
        "cvv": cvv,
    }[part]


def main():
    if len(sys.argv) != 2 or sys.argv[1] not in PARTS:
        raise SystemExit(f"usage: type_card.py {'|'.join(PARTS)}")
    card = os.environ.get("TEST_CARD", "")
    if card.count("|") != 2:
        raise SystemExit("No test card for this persona: do not pay. Report it and stop the payment.")
    part = sys.argv[1]
    text = card_part(card, part)
    log = os.environ.get("ECR_ACTION_LOG")
    if log:
        try:
            with open(log, "a", encoding="utf-8") as f:
                f.write(f"0\ttype\t[test card {part}]\n")
        except OSError:
            pass
    env = dict(os.environ, ECR_SHIM_QUIET="1")
    subprocess.run(["adb", "shell", "input", "keyevent", "KEYCODE_MOVE_END"], env=env)
    subprocess.run(["adb", "shell", "input", "keyevent", *(["67"] * 30)], env=env)
    subprocess.run(["adb", "shell", "input", "text", text], env=env)
    print(f"typed the test card {part}: check it on the next screenshot (do not copy the digits into any file)")


if __name__ == "__main__":
    main()
