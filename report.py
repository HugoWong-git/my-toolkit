dna = "ATGCGCATATGGCCTTAA"

length = len(dna)
gc = dna.count("G") + dna.count("C")
gc_percent = 100 * gc / length

at = dna.count("A") + dna.count("T")
at_percent = 100 * at / length

print("=== DNA Report ===")
print("Sequence:", dna)
print("Length:", length)
print("GC content:", round(gc_percent, 2), "%")
print("AT content:", round(at_percent, 2), "%")
print("A:", dna.count("A"),
      "T:", dna.count("T"),
      "G:", dna.count("G"),
      "C:", dna.count("C"))
