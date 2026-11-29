"""Builds chess-all-in-one.html: one file with chess.js and Stockfish embedded.
Run once:  python build.py   (needs internet only for this step)
Then double-click chess-all-in-one.html. No server, no extra files.
"""
import base64, os, urllib.request

HERE = os.path.dirname(os.path.abspath(__file__))
SOURCES = {
    "chess.min.js": "https://cdnjs.cloudflare.com/ajax/libs/chess.js/0.10.2/chess.min.js",
    "stockfish.js": "https://cdnjs.cloudflare.com/ajax/libs/stockfish.js/10.0.2/stockfish.js",
}

def get(name):
    local = os.path.join(HERE, name)
    if os.path.exists(local):            # use a manually saved copy if you have one
        print("Using local", name)
        return open(local, "rb").read()
    print("Downloading", name)
    req = urllib.request.Request(SOURCES[name], headers={"User-Agent": "Mozilla/5.0"})
    return urllib.request.urlopen(req, timeout=60).read()

chess = get("chess.min.js").decode("utf-8").replace("</script", "<\\/script")
stock = base64.b64encode(get("stockfish.js")).decode("ascii")

tpl = open(os.path.join(HERE, "chess-template.html"), encoding="utf-8").read()
out = tpl.replace("%%CHESS_JS%%", chess).replace("%%STOCKFISH_B64%%", stock)
dest = os.path.join(HERE, "chess-all-in-one.html")
open(dest, "w", encoding="utf-8").write(out)
print("Done ->", dest, f"({len(out)//1024} KB)")
