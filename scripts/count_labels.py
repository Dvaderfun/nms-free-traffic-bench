import glob, os
from collections import defaultdict
base = r'F:\phd\dataset\labels'
seq = defaultdict(lambda: [0, 0])
for f in glob.glob(os.path.join(base, 'test', '*.txt')):
    s = os.path.basename(f)[:9]
    with open(f) as fh:
        n = sum(1 for _ in fh)
    seq[s][0] += 1; seq[s][1] += n
for s in sorted(seq):
    print(f"{s} frames={seq[s][0]} boxes={seq[s][1]}")
for split in ('train5', 'val'):
    fr = bx = 0
    for f in glob.glob(os.path.join(base, split, '*.txt')):
        fr += 1
        with open(f) as fh:
            bx += sum(1 for _ in fh)
    print(f"{split} frames={fr} boxes={bx}")
