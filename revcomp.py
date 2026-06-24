dna = "ATGC"
pairs = {"A": "T", "T": "A", "G": "C", "C": "G"}
comp = "".join(pairs[b] for b in dna)
print("Reverse complement:", comp[::-1])
