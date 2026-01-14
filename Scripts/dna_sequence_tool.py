case = int(input("Choose the function to perform by entering the corresponding number: \n1. Find the length of DNA sequence \n2. Convert DNA sequence to RNA \n3. Return the reverse complement of DNA sequence \n"))
atgc = "ATGC"

match case:
    case 1:
        while True:
            dna = input("Enter a DNA sequence: ").upper().replace(" ", "")

            if all(i in atgc for i in dna):
                print(f"The length of given DNA sequence is {len(dna)}")
                break
            else:
                print("Invalid DNA sequence entered. Use only A, T, G, C.")

    case 2:
        while True:
            dna = input("Enter a DNA sequence: ").upper().replace(" ", "")

            if all(i in atgc for i in dna):
                rna = dna.replace("T", "U")
                print(f"Converted RNA sequence is {rna}")
                break
            else:
                print("Invalid DNA sequence entered. Use only A, T, G, C.")
        
    case 3:
        while True:
            dna = input("Enter a DNA sequence: ").upper().replace(" ", "")

            if all(i in atgc for i in dna):
                complement = str.maketrans("ATGC", "TACG")
                reverse = dna.translate(complement)[::-1]
                print("Reverse complement:", reverse)
                break
            else:
                print("Invalid DNA sequence. Use only A, T, G, C.")