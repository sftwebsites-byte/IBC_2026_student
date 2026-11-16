#!/usr/bin/env python3
import csv
from pathlib import Path

# I read the supplied codon table and pair each codon with its symbol.
folder = Path(__file__).resolve().parent
codon_table = {}
with (folder / "CodonTable.tsv").open() as infile:
    for row in csv.DictReader(infile, delimiter="\t"):
        codon_table[row["Codon"]] = row["Symbol"]

# I split the input at spaces and translate each codon in order.
sequence = "CTA GGA GTG ATT TCG"
codons = sequence.split()
amino_acids = [codon_table[codon] for codon in codons]
print(amino_acids)
