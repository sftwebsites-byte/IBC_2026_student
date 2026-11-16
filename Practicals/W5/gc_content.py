#!/usr/bin/env python3
from pathlib import Path

# I collect sequence lines until I reach the next FASTA header.
folder = Path(__file__).resolve().parent
sequences = {}
name = None
with (folder / "Turkey_transcripts_15.fasta").open() as infile:
    for line in infile:
        line = line.strip()
        if not line:
            continue
        if line.startswith(">"):
            name = line[1:].split()[0]
            sequences[name] = ""
        else:
            if name is None:
                raise ValueError("Sequence appears before its FASTA header")
            sequences[name] += line.upper()

# I write the accession and GC fraction, separated by a tab.
# I mark an empty record as NA because its GC fraction is undefined.
with (folder / "gc_content.tsv").open("w") as outfile:
    for name, sequence in sequences.items():
        if sequence:
            gc = (sequence.count("G") + sequence.count("C")) / len(sequence)
            outfile.write(f"{name}\t{gc:.6f}\n")
        else:
            outfile.write(f"{name}\tNA\n")
