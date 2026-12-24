"""Generate the reverse complement of a DNA sequence."""

COMPLEMENT = {"A": "T", "T": "A", "C": "G", "G": "C"}


def clean_sequence(sequence):
    """Remove spaces/newlines and convert to uppercase."""
    return "".join(sequence.split()).upper()


def validate(sequence):
    """Raise ValueError if the sequence is empty or has invalid bases."""
    if not sequence:
        raise ValueError("the sequence is empty")
    invalid = sorted(set(sequence) - set(COMPLEMENT))
    if invalid:
        raise ValueError(f"invalid characters: {', '.join(invalid)}")


def complement(sequence):
    """Replace each base with its complement."""
    return "".join(COMPLEMENT[base] for base in sequence)


def reverse_complement(sequence):
    """Complement the sequence, then reverse it."""
    return complement(sequence)[::-1]


def show(sequence):
    sequence = clean_sequence(sequence)
    try:
        validate(sequence)
    except ValueError as error:
        print(f"\nError: {error}")
        return
    print(f"\nOriginal           (5'->3'): {sequence}")
    print(f"Complement         (3'->5'): {complement(sequence)}")
    print(f"Reverse complement (5'->3'): {reverse_complement(sequence)}")


def main():
    for sample in ["ATGCGT", "ggatccaa", "TTAACGGCTA"]:
        show(sample)

    user_sequence = input("\nEnter your own DNA sequence (or press Enter to quit): ")
    if user_sequence.strip():
        show(user_sequence)


if __name__ == "__main__":
    main()
