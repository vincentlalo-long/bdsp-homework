import sys

current_kmer = None
current_count = 0

for line in sys.stdin:
    line = line.strip()
    if not line:
        continue
    
    try:
        kmer, count = line.split('\t', 1)
        count = int(count)
    except ValueError:
        continue

    if current_kmer == kmer:
        current_count += count
    else:
        if current_kmer:
            print("{0}\t{1}".format(current_kmer, current_count))
        current_kmer = kmer
        current_count = count


if current_kmer:
    print("{0}\t{1}".format(current_kmer, current_count))
