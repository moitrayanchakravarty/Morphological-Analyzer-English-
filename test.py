# test.py

from analyzer import analyze

test_words = [
    "cats",
    "dogs",
    "parties",
    "running",
    "walked",
    "stopped",
    "went",
    "children",
    "plays",
    "was",
    "hollering",
]


def pretty_print_analysis(word: str, analysis: dict) -> str:
    stem = analysis.get("stem", word)
    pos = analysis.get("pos", "UNK")
    feats = "" if not analysis.get("features") else " " + " ".join("+" + f for f in analysis["features"]) 
    return f"{stem} +{pos}{feats}"


for word in test_words:
    print(f"{word:10} -> {pretty_print_analysis(word, analyze(word))}")
