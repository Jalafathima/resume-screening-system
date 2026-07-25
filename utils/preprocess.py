import re


# Keep preprocessing self-contained so deployment does not depend on downloading
# a language model at build time.
STOP_WORDS = {
    "a", "an", "and", "are", "as", "at", "be", "by", "for", "from",
    "in", "is", "it", "of", "on", "or", "that", "the", "this", "to",
    "with", "you", "your",
}


def preprocess(text):
    tokens = re.findall(r"[a-zA-Z]+", text.lower())
    return " ".join(token for token in tokens if token not in STOP_WORDS)
    
