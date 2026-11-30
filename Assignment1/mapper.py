import sys

K = 9
prev_tail = ""

for line in sys.stdin:
    line = line.strip()
    if not line:
        continue
    if line.startswith('>'):
        prev_tail = ""
        continue

    line = line.upper()
    combined = prev_tail + line
    seq_len = len(combined)

    for i in range(seq_len - K + 1):
        kmer = combined[i:i+K]
        print("{0}\t1".format(kmer))

    if len(combined) >= K - 1:
        prev_tail = combined[-(K - 1):]
    else:
        prev_tail = combined
