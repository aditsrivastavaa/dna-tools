def validate_dna(seq):
    seq = seq.upper().replace(" ", "")
    return all(base in "ATGC" for base in seq)

def dna_length(seq):
    return len(seq)

def transcribe_dna(seq):
    return seq.replace("T", "U")

def reverse_complement(seq):
    complement = str.maketrans("ATGC", "TACG")
    return seq.translate(complement)[::-1]

def gc_content(seq):
    gc = ((seq.count("G") + seq.count("C")) / len(seq)) * 100
    return gc

def nucleotide_frequency(seq):
    freq = {"A": 0, 
            "T": 0, 
            "G": 0, 
            "C": 0}
    for base in seq:
        freq[base] += 1
    result = "Nucleotide frequency:\n"
    for base, count in freq.items():
        result += f"{base}: {count}\n"
    return result.strip()