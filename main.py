"""
Three Perfect Replies, None Sent.

This entry is built around a very specific, very recognisable failure:
the message was not ignored, and it was certainly not unread. It was
read promptly, thought about carefully, and answered three separate
times with increasing polish. The first imagined reply was warm and
brief. The second was funnier, with exactly the right amount of
self-deprecation. The third was the masterpiece, balanced, sincere,
and apparently so complete that the brain filed the whole exchange
under "handled" and moved on.

That is the joke, and also the confession. The guilt in a late reply
rarely comes from not caring. More often it comes from caring in a
way that produces drafts instead of delivery. Every unsent version
raises the standard for the real one, until sending anything ordinary
feels like betraying the perfect replies that existed only in the
sender's head. Silence, absurdly, starts to look safer than a merely
good answer.

The line therefore begins with an apology but refuses the usual vague
excuses about being busy. It admits the stranger truth: effort was
spent, attention was paid, and still the other person received
nothing. The number three gives the confession its comic precision,
because one forgotten reply is an accident, while three perfect ones
suggest a small, dedicated writing department that forgot to press
send. The final turn, "sent none of them", lands the punchline by
contrasting all that private excellence with a public result of zero.

There is affection underneath the humour. Anyone who has stared at a
chat thread, rehearsed a response in the shower, and then watched the
timestamp grow older will recognise themselves here. The apology
works because it tells the recipient they mattered enough to inspire
three attempts, even if the delivery system, meaning the sender,
failed completely.

Revision note: this second pass keeps the exact apology intact while
checking that the confession stays specific, funny, and immediately
recognisable to anyone who has ever mentally answered and vanished.
"""

import os
from pathlib import Path

TEXT = "Apologies — I read your message, composed three perfect replies in my head, and sent none of them."


def main() -> None:
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(TEXT + "\n", encoding="utf-8")
    print(TEXT)


if __name__ == "__main__":
    main()
