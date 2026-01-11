atgc = "ATGC"
while True:
    dna = input("Enter a DNA sequence: ").upper().replace(" ", "")

    if all(i in atgc for i in dna):
        print(f"The length of given DNA sequence is {len(dna)}.")
        break
    else:
        print("Invalid DNA sequence entered. Use only A, T, G, C.")