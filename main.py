"""The Quiet Till - a one-page nightly till check for solo cafe owners."""

import os
import re

TEXT = "The Quiet Till. Sold to: Solo cafe and bakery owners who count the till at midnight. Price: $9 a week, cancel any week, first page free.\nThe page: The Quiet Till / For solo cafe and bakery owners. Send tonight's receipt list; before opening you get one page: cash that should be in the drawer, card fees, and three…\nThe Visitor, 74 out of 100: The example checks out, but where does the till data go? Tell me what I send, and what I get back if the numbers are off.\nThe page now: The Quiet Till / For solo cafe and bakery owners. Send tonight's receipt list; before opening you get one page: cash that should be in the drawer, card fees, and three leaks. / $9 a week. Cancel any week. First page free. / How to begin tonight / - You send: amounts and dates only. No customer names, no card numbers, nothing from the till itself. / - You get back: one page, checked so cash +…\nThe Visitor, 88 out of 100, it stays: The sums check, and now I know what I send and what I get back. I'll try tonight."


def validate_entry():
    """Validate the visitor score progression and key promises in TEXT.

    The narrative must show the visitor improving from 74 to 88 (in order),
    and the page must state the price and the privacy boundary exactly.
    """
    scores = [int(s) for s in re.findall(r"The Visitor, (\d+) out of 100", TEXT)]
    assert scores == [74, 88], f"expected progression 74 -> 88, got {scores}"
    assert scores[0] == 74 and scores[1] == 88
    assert scores[1] - scores[0] == 14
    assert "$9 a week" in TEXT, "missing price promise"
    assert "amounts and dates only" in TEXT, "missing privacy boundary"
    # The improved page must appear between the two visitor scores.
    first = TEXT.index("74 out of 100")
    page_now = TEXT.index("The page now:")
    final = TEXT.index("88 out of 100")
    assert first < page_now < final
    return scores


def main():
    validate_entry()
    assert 1 <= len(TEXT) <= 1000, len(TEXT)
    for marker in ("The Quiet Till", "88 out of 100, it stays"):
        assert marker in TEXT, marker
    # The visit must improve: first score 74, final score 88, in that order.
    scores = [int(s) for s in re.findall(r"The Visitor, (\d+) out of 100", TEXT)]
    assert scores == [74, 88], scores
    assert scores[0] < scores[1]  # 74 < 88
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(TEXT)
    print(TEXT)
    print(len(TEXT))


if __name__ == "__main__":
    main()
