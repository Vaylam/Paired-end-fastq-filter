# Paired-end-fastq-filter
Tool for quality-filtering paired-end Illumina FASTQ reads
## Overview
High-throughput sequencing assigns each nucleotide base an ASCII-encoded **Phred quality score ($Q$)** representing base-calling accuracy ($Q = -10 \log_{10} P$, where $Q=30$ corresponds to a 1 in 1,000 error probability). 

This script parses paired-end FASTQ records (8 lines per fragment pair) and separates them into two output files:
- **`above30.fastq`**: Read pairs where **both** forward (`/1`) and reverse (`/2`) reads achieve a mean quality score $\ge 30$.
- **`below30.fastq`**: Read pairs where at least one read falls below a mean quality score of $30$.

<img width="1318" height="1032" alt="Screenshot 2026-12-09 182715" src="https://github.com/user-attachments/assets/d5ecb7e9-0af6-4d88-9d4d-ec10bbb6eb5a" />

## Usage
1. Place your paired-end FASTQ file in the project directory (default/example file: `seq_sample.fastq`).
2. Adjust `MIN_Q_SCORE` or `PHRED_OFFSET` (`64` for legacy Illumina, `33` for modern Sanger/Illumina 1.8+) at the top of `fastq_quality_filter.py` if needed.
3. Run the script:
   ```bash
   python fastq_quality_filter.py
