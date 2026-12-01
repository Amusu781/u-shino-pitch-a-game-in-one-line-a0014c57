import os

OUT = os.environ.get('MAKEFUN_OUT', '/output')
os.makedirs(OUT, exist_ok=True)

# Clear only the contents of OUT, never OUT itself.
for name in os.listdir(OUT):
    path = os.path.join(OUT, name)
    if os.path.isdir(path):
        for root, dirs, files in os.walk(path, topdown=False):
            for f in files:
                os.remove(os.path.join(root, f))
            for d in dirs:
                os.rmdir(os.path.join(root, d))
        os.rmdir(path)
    else:
        os.remove(path)

ENTRY = "Paper Storm: fold origami weather over a paper city \u2014 crease a crane and it rains, and one wrong crease sends your streets flying."

assert 1 <= len(ENTRY) <= 140, "entry must be 1-140 characters"
assert ENTRY.strip(), "entry must not be only whitespace"

with open(os.path.join(OUT, 'entry.txt'), 'w', encoding='utf-8') as f:
    f.write(ENTRY)
