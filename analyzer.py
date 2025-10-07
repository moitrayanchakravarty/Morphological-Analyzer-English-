def analyze(word: str) -> dict:

    # Basic normalization
    if not isinstance(word, str):
        raise TypeError("word must be a string")
    orig = word
    w = word.strip().lower()
    result = {"word": w, "stem": w, "pos": "UNK", "features": []}

    if not w:
        return result

    # Small irregulars 
    irregulars = {
        "went": ("go", "V", ["PAST"]),
        "was": ("be", "V", ["PAST"]),
        "were": ("be", "V", ["PAST"]),
        "children": ("child", "N", ["PL"]),
        "gone": ("go", "V", ["PASTP"]),
        "made": ("make", "V", ["PAST"]),
        "ran": ("run", "V", ["PAST"]),
    }
    if w in irregulars:
        stem, pos, feats = irregulars[w]
        result.update({"stem": stem, "pos": pos, "features": feats})
        return result

    
    common_verbs = {
        "be",
        "have",
        "do",
        "say",
        "make",
        "go",
        "take",
        "see",
        "come",
        "think",
        "look",
        "want",
        "give",
        "use",
        "find",
        "tell",
        "ask",
        "work",
        "seem",
        "feel",
        "try",
        "leave",
        "call",
        "play",
        "walk",
        "run",
        "stop",
        "watch",
    }

    vowels = set("aeiou")

    def is_cvc(stem: str) -> bool:
       
        if len(stem) < 3:
            return False
        a, b, c = stem[-3], stem[-2], stem[-1]
        return (a not in vowels) and (b in vowels) and (c not in vowels) and (c not in "wxy")

    
    if w.endswith("ies") and len(w) > 3:
        stem = w[:-3] + "y"
        result.update({"stem": stem, "pos": "N", "features": ["PL"]})
        return result

  
    if any(w.endswith(suf) for suf in ("ches", "shes", "xes", "zes", "oes")):
        stem = w[:-2]
        result.update({"stem": stem, "pos": "N", "features": ["PL"]})
        return result

  
    if w.endswith("s") and not w.endswith("ss"):
      
        base = w[:-1]
        if base in common_verbs:
            result.update({"stem": base, "pos": "V", "features": ["3SG"]})
        else:
            result.update({"stem": base, "pos": "N", "features": ["PL"]})
        return result

 
    
    if w.endswith("ies") and len(w) > 3:
        stem = w[:-3] + "y"
        result.update({"stem": stem, "pos": "V", "features": ["3SG"]})
        return result

    if w.endswith("es"):
        base = w[:-2]
        
        if base in common_verbs or any(base.endswith(s) for s in ("ch", "sh", "x", "s", "z", "o")):
            result.update({"stem": base, "pos": "V", "features": ["3SG"]})
            return result

  
    if w.endswith("ing") and len(w) > 3:
        core = w[:-3]
       
        if core.endswith(core[-1] * 2):
            stem = core[:-1]
            result.update({"stem": stem, "pos": "V", "features": ["GER"]})
            return result

      
        if core + "e" in common_verbs:
            stem = core + "e"
            result.update({"stem": stem, "pos": "V", "features": ["GER"]})
            return result

       
        if is_cvc(core):
            stem = core
            result.update({"stem": stem, "pos": "V", "features": ["GER"]})
            return result

       
        stem = core
        result.update({"stem": stem, "pos": "V", "features": ["GER"]})
        return result


    if w.endswith("ied") and len(w) > 3:
        
        stem = w[:-3] + "y"
        result.update({"stem": stem, "pos": "V", "features": ["PAST"]})
        return result

    if w.endswith("ed") and len(w) > 2:
        core = w[:-2]
      
        if core.endswith(core[-1] * 2):
            stem = core[:-1]
            result.update({"stem": stem, "pos": "V", "features": ["PAST"]})
            return result

     
        if core + "e" in common_verbs:
            stem = core + "e"
            result.update({"stem": stem, "pos": "V", "features": ["PAST"]})
            return result

        stem = core
        result.update({"stem": stem, "pos": "V", "features": ["PAST"]})
        return result


    return result


if __name__ == "__main__":
    while True:
        try:
            word = input("Enter a word (or 'quit' to exit): ").strip()
            if word.lower() == "quit":
                break
            analysis = analyze(word)
           
            stem = analysis.get("stem", analysis.get("word"))
            pos = analysis.get("pos", "UNK")
            feats = "" if not analysis.get("features") else " " + " ".join("+" + f for f in analysis["features"]) 
            print(f"Analysis: {stem} +{pos}{feats}")
        except KeyboardInterrupt:
            break
        except EOFError:
         
            break
