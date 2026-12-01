
# Gene Expression: Transcription and Translation

# Genetic code
genetic_code = {
    'UUU': 'Phe', 'UUC': 'Phe',
    'UUA': 'Leu', 'UUG': 'Leu',
    'UCU': 'Ser', 'UCC': 'Ser',
    'UCA': 'Ser', 'UCG': 'Ser',
    'UAU': 'Tyr', 'UAC': 'Tyr',
    'UAA': 'STOP', 'UAG': 'STOP',
    'UGU': 'Cys', 'UGC': 'Cys',
    'UGA': 'STOP', 'UGG': 'Trp',

    'CUU': 'Leu', 'CUC': 'Leu',
    'CUA': 'Leu', 'CUG': 'Leu',
    'CCU': 'Pro', 'CCC': 'Pro',
    'CCA': 'Pro', 'CCG': 'Pro',
    'CAU': 'His', 'CAC': 'His',
    'CAA': 'Gln', 'CAG': 'Gln',
    'CGU': 'Arg', 'CGC': 'Arg',
    'CGA': 'Arg', 'CGG': 'Arg',

    'AUU': 'Ile', 'AUC': 'Ile',
    'AUA': 'Ile', 'AUG': 'Met',
    'ACU': 'Thr', 'ACC': 'Thr',
    'ACA': 'Thr', 'ACG': 'Thr',
    'AAU': 'Asn', 'AAC': 'Asn',
    'AAA': 'Lys', 'AAG': 'Lys',
    'AGU': 'Ser', 'AGC': 'Ser',
    'AGA': 'Arg', 'AGG': 'Arg',

    'GUU': 'Val', 'GUC': 'Val',
    'GUA': 'Val', 'GUG': 'Val',
    'GCU': 'Ala', 'GCC': 'Ala',
    'GCA': 'Ala', 'GCG': 'Ala',
    'GAU': 'Asp', 'GAC': 'Asp',
    'GAA': 'Glu', 'GAG': 'Glu',
    'GGU': 'Gly', 'GGC': 'Gly',
    'GGA': 'Gly', 'GGG': 'Gly'
}

# Input DNA template strand
dna = input("Enter DNA sequence: ").upper()

# Check valid DNA sequence
if not dna or any(base not in "ATGC" for base in dna):
    print("Invalid DNA sequence")

else:
    # Transcription: DNA to complementary mRNA
    transcription = {
        'A': 'U',
        'T': 'A',
        'G': 'C',
        'C': 'G'
    }

    mrna = ''.join(transcription[base] for base in dna)

    print("DNA Sequence:", dna)
    print("mRNA Sequence:", mrna)

    # Translation: mRNA to protein
    protein = []

    # Find start codon
    start = mrna.find('AUG')

    if start == -1:
        print("Start codon not found")

    else:
        for i in range(start, len(mrna) - 2, 3):
            codon = mrna[i:i + 3]
            amino_acid = genetic_code[codon]

            if amino_acid == 'STOP':
                break

            protein.append(amino_acid)

        print("Protein Sequence:", '-'.join(protein))
