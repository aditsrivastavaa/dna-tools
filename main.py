from src.dna_tools import *

while True:
    print("\nChoose operation:")
    print("1. Find length of DNA Sequence")
    print("2. DNA to RNA Conversion")
    print("3. Find Reverse Complement")
    print("4. Calculate the GC Content")
    print("5. Check the Nucleotide Frequency")
    print("6. Exit")

    choice = input("Enter choice: ").strip()

    if choice == "6":
        print("Program Exited")
        break

    if choice not in {"1", "2", "3", "4", "5"}:
        print("Invalid option. Select one of the operations.")
        continue
    
    match choice:
        case "1":
            print("Find length of DNA sequence.")
        case "2":
            print("DNA to RNA Conversion.")
        case "3":
            print("Find Reverse Complement.")
        case "4":
            print("Calculate the GC Content.")
        case "5":
            print("Check the Nucleotide Frequency.")

    while True:
        dna = input("Enter DNA sequence (or type 'back' to change the operation): ").upper().replace(" ", "")

        if dna == "BACK":
            break

        if not validate_dna(dna):
            print("Invalid DNA sequence. Try again.")
            continue

        match choice:
            case "1":
                print(f"Length of given sequence is {dna_length(dna)}")
            case "2":
                print(f"RNA Conversion: {transcribe_dna(dna)}")
            case "3":
                print(f"Reverse complement: {reverse_complement(dna)}")
            case "4":
                print(f"GC Content: {gc_content(dna):.2f}%")
            case "5":
                print(nucleotide_frequency(dna))

        exit()