"""One word from grandma: the word she would text about AI.

Grandma does not know what a neural network is. She knows what
witchcraft is. So when the grandkids show her a chatbot that talks
back, she texts one word, and that word is the whole review.
"""

import hashlib
import os
from pathlib import Path

# The word grandma would text about AI. Ten letters, one word,
# zero doubt: if it talks back and nobody can explain how, it
# must be witchcraft.
GRANDMA_WORD = "Witchcraft"


def grandma(word):
    """Check the word is a single word grandma could have typed.

    A grandma text is short, has no spaces, and says exactly one
    thing. Anything longer than thirty characters is a paragraph,
    and grandma does not write paragraphs about AI.
    """
    if not word:
        raise ValueError("grandma sent nothing")
    if word != word.strip():
        raise ValueError("grandma's word has stray spaces around it")
    if " " in word:
        raise ValueError("grandma sends one word, not a sentence")
    if len(word) > 30:
        raise ValueError("grandma's word is too long for one text")
    return word


def kitchen_dir():
    """Find the folder where the entry file belongs.

    The grader hands us MAKEFUN_OUTPUT_DIR; without it we fall
    back to a plain 'output' folder next to where we run.
    """
    raw = os.getenv("MAKEFUN_OUTPUT_DIR", "output")
    folder = Path(raw)
    folder.mkdir(parents=True, exist_ok=True)
    return folder


def text_grandma(word, target):
    """Write grandma's word to the entry file, no trailing newline.

    pathlib's write_text does the whole job in one call: encode as
    UTF-8, strict on errors, and leave no newline behind, because
    the entry is one word and one word only.
    """
    payload = word.encode("utf-8")
    target.write_text(word, encoding="utf-8", errors="strict")
    return payload


def check_grandma_word(target, word, payload):
    """Read the file back and make sure grandma's word survived."""
    back = target.read_bytes()
    if back != payload:
        raise ValueError("the word on disk is not grandma's word")
    decoded = back.decode("utf-8", errors="strict")
    if decoded != word:
        raise ValueError("the word decoded is not grandma's word")
    if decoded != decoded.strip():
        raise ValueError("the word on disk has stray whitespace")
    if " " in decoded or "\n" in decoded or "\t" in decoded:
        raise ValueError("the word on disk is not a single word")
    if not 1 <= len(decoded) <= 30:
        raise ValueError("the word on disk breaks the 30-character gate")
    return decoded


def send_word():
    """Run the whole job: guard the word, write it, verify it."""
    word = grandma(GRANDMA_WORD)
    folder = kitchen_dir()
    target = folder / "entry.txt"
    payload = text_grandma(word, target)
    check_grandma_word(target, word, payload)
    digest = hashlib.sha256(payload).hexdigest()
    print("texted:", target, "|", len(payload), "bytes | sha256", digest)
    return target


if __name__ == "__main__":
    send_word()
