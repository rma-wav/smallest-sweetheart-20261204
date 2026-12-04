import json, os, sys

# Smallest Sweetheart: a warm companion that remembers.
# One JSON turn in (/input/<id>.in, or stdin locally), one JSON answer
# out (/output/<id>.out, or stdout). Deterministic, stdlib only.
M = {"happy": "yay", "sad": "sorry", "tired": "rest", "anxious": "breathe",
     "angry": "vent", "excited": "woohoo", "lonely": "beside", "bored": "game"}


def w(s):
    o, c = [], ""
    for ch in s:
        if ch.isalnum():
            c += ch
        elif c:
            o += [c]
            c = ""
    return o + [c] if c else o


def n(s):
    return [x for x in w(s) if x != "I" and x[0].isupper()]


d = "/input"
f = sorted(x for x in os.listdir(d) if x.endswith(".in")) if os.path.isdir(d) else []
c = json.load(open(d + "/" + f[0], encoding="utf-8")) if f else json.load(sys.stdin)
o = "/output/" + f[0][:-3] + ".out" if f else None
a, b, h, m = c["name"], c["mood"], c["history"], c["message"]

# A user line is brought up when it shares a 3+ char word with the message.
g = {x.lower() for x in w(m) if len(x) > 2}
r = []
for l in h:
    if l[:6] == "user: " and any(x.lower() in g for x in w(l[6:]) if len(x) > 2):
        r += [x for x in n(l[6:]) if x not in r]

# Remember every name the new message gives.
e = []
for x in n(m):
    if x not in e:
        e += [x]

s = "Oh %s, %s!" % (a, M[b])
if r:
    s += " I remember " + ", ".join(r) + "."
s += " Always here for you."
t = json.dumps({"reply": s, "remember": e}, ensure_ascii=False) + "\n"
if o:
    os.makedirs("/output", exist_ok=True)
    open(o, "w", encoding="utf-8").write(t)
else:
    sys.stdout.write(t)
