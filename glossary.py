"""Search the bundled Arabic-English engineering glossary."""
import csv, os
_PATH=os.path.join(os.path.dirname(__file__),"data","glossary.csv")
def entries():
    with open(_PATH,encoding="utf-8") as f: return list(csv.DictReader(f))
def translate(term):
    t=term.strip().lower()
    for e in entries():
        if e["english"].lower()==t: return e["arabic"]
        if e["arabic"]==term.strip(): return e["english"]
    return None
def search(query):
    q=query.lower()
    return [e for e in entries() if q in e["english"].lower() or query in e["arabic"]]
