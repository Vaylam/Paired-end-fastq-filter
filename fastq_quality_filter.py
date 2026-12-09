"""
Paired-End FASTQ Quality Filter
Filters paired-end Illumina sequencing reads based on mean Phred quality (Q) scores.
"""

"""Change file names, quality threshold, and PHRED offset for your own use."""
INPUT_FILE = "seq_sample.fastq" # Name of input file
PASSED_FILE = "above30.fastq" # Output file for read pairs that pass filter
FAILED_FILE = "below30.fastq" # Output file for read pairs that fail filter
MIN_Q_SCORE = 30 # Quality score threshold
PHRED_OFFSET = 64  # Phred+64. Use 33 for modern Illumina (Phred+33) 


def mean_phred_score(quality_str, offset=PHRED_OFFSET):
    """Calculate the average Phred quality score from an ASCII quality string."""
    total = 0
    for char in quality_str:
        total += ord(char) - offset
    return total / len(quality_str)


def format_fastq_record(record_lines):
    """Join a list of FASTQ lines back into standard newline-separated format."""
    formatted = ""
    for line in record_lines:
        formatted += line + "\n"
    return formatted


def filter_paired_reads(input_path, passed_path, failed_path):
    """Separate paired-end FASTQ records where both reads meet the Q-score threshold."""
    passed_count = 0
    failed_count = 0

    with (
        open(input_path, "r") as file_in,
        open(passed_path, "w") as above_out,
        open(failed_path, "w") as below_out,
    ):
        lines = [line.strip() for line in file_in]

        # Each paired-end entry spans 8 lines (4 lines for /1 read, 4 lines for /2 read)
        for i in range(0, len(lines), 8):
            pair = lines[i : i + 8]
            read1_q = mean_phred_score(pair[3])
            read2_q = mean_phred_score(pair[7])

            if read1_q >= MIN_Q_SCORE and read2_q >= MIN_Q_SCORE:
                above_out.write(format_fastq_record(pair))
                passed_count += 1
            else:
                below_out.write(format_fastq_record(pair))
                failed_count += 1

    print(f"Filtering complete: {passed_count} pairs >= Q{MIN_Q_SCORE}, "
          f"{failed_count} pairs < Q{MIN_Q_SCORE}.")

# Checks if Python file is being run directly or imported into another Python file
if __name__ == "__main__":
    filter_paired_reads(INPUT_FILE, PASSED_FILE, FAILED_FILE)
    # Then calls the filtering function using input and output filenames 
