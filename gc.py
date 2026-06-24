dna = "ATGCGCATATGGCC"
gc = dna.count("G") + dna.count("C")
print("GC content:", 100 * gc / len(dna), "%")
