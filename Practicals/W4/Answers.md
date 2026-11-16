# Week 4 Practical
**Sahil Ghani — BIOL 2214**

## About you
I store my name, favorite color, favorite activity, and favorite animal as strings. I use each variable in a print statement so that changing a variable updates the corresponding output. I included a shebang so the script identifies Python 3 as its interpreter.

### My script
```python
#!/usr/bin/env python3
# I store my information in string variables.
name = "Sahil Ghani"
favorite_color = "Black"
favorite_activity = "Working out"
favorite_animal = "Lion"

# I print each label with its corresponding variable.
print("My name:", name)
print("My favorite color:", favorite_color)
print("My favorite activity:", favorite_activity)
print("My favorite animal:", favorite_animal)
```

### Output
```text
My name: Sahil Ghani
My favorite color: Black
My favorite activity: Working out
My favorite animal: Lion
```

## Codon to amino acid
I read the supplied tab-separated codon table and create a dictionary with the Codon column as keys and the Symbol column as values. I split the input string at its spaces, look up each codon, and save the resulting amino acid symbols as a list in the same order.

### My script
```python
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
```

### Output
```text
['L', 'G', 'V', 'I', 'S']
```

I translate CTA to leucine, GGA to glycine, GTG to valine, ATT to isoleucine, and TCG to serine.

## Running my scripts
From the repository root, I run:
```bash
python3 Practicals/W4/about_me.py
python3 Practicals/W4/codon_to_amino_acid.py
```

[Course instructions](https://github.com/rmarquezp/IntroBiolComp-2026/blob/main/Python/W4-BasicProgramming.md)
