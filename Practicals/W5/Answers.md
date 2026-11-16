# Week 5 Practical
**Sahil Ghani — BIOL 2214**

## Baking a cake
I break the recipe into preparation, mixing, baking, and checking. I use a loop to keep checking the cake if batter still sticks to the knife. I follow the assignment's temperature and timing.

### My pseudocode
```text
START
    I gather flour, eggs, milk, butter, and sugar in the recipe's quantities.
    I gather a mixing bowl, mixing tool, oven pan, knife, and oven mitts.
    I preheat the oven to 400 degrees Fahrenheit.
    I grease the oven pan.
    I measure the ingredients.
    I combine the flour, eggs, milk, butter, and sugar in the bowl.
    I mix until the ingredients form an even batter.
    I pour the batter into the prepared pan.
    I place the pan in the preheated oven.
    I bake for 20 minutes.
    I carefully insert a knife into the center of the cake.
    WHILE batter sticks to the knife:
        I bake for another short interval, such as 2 minutes.
        I clean the knife and test the center again.
    I turn off the oven.
    I remove the cake with oven mitts.
    I let the cake cool before serving.
END
```

## Fizz buzz
I check whether each number is divisible by both 3 and 5 before checking either divisor individually. Otherwise, a multiple of 15 would match the first individual condition and miss the combined result. I use the conventional spelling "fizzbuzz" for the combined word; the prompt spells it "fissbuzz."

### My pseudocode
```text
START
    FOR each integer from 1 through 100, inclusive:
        IF the integer is divisible by both 3 and 5:
            I output "fizzbuzz".
        ELSE IF the integer is divisible by 3:
            I output "fizz".
        ELSE IF the integer is divisible by 5:
            I output "buzz".
        ELSE:
            I output the integer.
END
```

### My program
```python
#!/usr/bin/env python3
# I include 100 by making the exclusive upper limit 101.
for number in range(1, 101):
    # I check both divisors first so multiples of 15 get the combined word.
    if number % 3 == 0 and number % 5 == 0:
        print("fizzbuzz")
    elif number % 3 == 0:
        print("fizz")
    elif number % 5 == 0:
        print("buzz")
    else:
        print(number)
```

I saved all 100 output lines in [fizzbuzz_output.txt](fizzbuzz_output.txt). The first 10 match the example in the instructions. My program outputs fizzbuzz for 15 and buzz for 100.

## GC content from FASTA
I use the exact Turkey_transcripts_15.fasta file named in the assignment. I recognize headers by the > character and use the first part of each header as the sequence name. I join all sequence lines for each record so that wrapped sequences are handled correctly.

For each sequence, I count G and C and divide their sum by the sequence length. I report GC content as a fraction from 0 to 1, rounded to six decimal places. I write the sequence name and fraction to [gc_content.tsv](gc_content.tsv), separated by a tab, without a header. All 15 records in this input contain sequence data.

### My program
```python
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
```

### Results
| Sequence | GC fraction |
|---|---|
| NM_001281869.1 | 0.442275 |
| NM_001282121.1 | 0.568306 |
| NM_001285787.1 | 0.446841 |
| NM_001291403.1 | 0.446996 |
| NM_001291881.2 | 0.478261 |
| NM_001291914.2 | 0.512723 |
| NM_001292044.1 | 0.403263 |
| NM_001293049.1 | 0.571536 |
| NM_001294275.3 | 0.591760 |
| NM_001303146.1 | 0.654321 |
| NM_001303148.1 | 0.425676 |
| NM_001303149.1 | 0.436102 |
| NM_001303150.1 | 0.491575 |
| NM_001303151.1 | 0.469985 |
| NM_001303153.1 | 0.455405 |

## Running my scripts
From the repository root, I run:
```bash
python3 Practicals/W5/fizzbuzz.py
python3 Practicals/W5/gc_content.py
```

[Course instructions](https://github.com/rmarquezp/IntroBiolComp-2026/blob/main/Python/W5-FlowOfPrograms.md)
