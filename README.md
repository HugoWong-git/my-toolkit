# My Bioinformatics Toolkit

Small Python tools for basic DNA sequence analysis.

## What it does

This repository contains beginner-friendly Python scripts for simple DNA sequence analysis, including GC content, sequence length, base composition, reverse complement generation, and a combined DNA mini-report.

## Installation

1. Make sure Python 3 is installed.
2. Clone this repository and enter the project folder.

```bash
git clone https://github.com/HugoWong-git/my-toolkit.git
cd my-toolkit
```

## Usage

Run each tool with Python 3:

```bash
python3 gc.py
python3 length.py
python3 bases.py
python3 revcomp.py
python3 report.py
```

## Example output

```text
GC content: 57.142857142857146%
Sequence length: 14
A : 3
T : 3
G : 4
C : 4
Reverse complement: GCAT

=== DNA Report ===
Sequence: ATGCGCATATGGCCTTAA
Length: 18
GC content: 44.44%
AT content: 55.56%
A: 4 T: 5 G: 4 C: 5
```

## Biology notes

- GC content is the percentage of guanine and cytosine bases in the sequence.
- AT content is the percentage of adenine and thymine bases in the sequence.
- Base counts show the nucleotide composition of the DNA sequence.
- These values are useful for quick sequence characterization and simple biological interpretation.

## License

This project uses the MIT License.
