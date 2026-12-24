# Restriction Enzyme Redundancy with Biopython

A small Python program that checks how many restriction enzymes in Biopython read the same DNA recognition site.

## Results

| Measure | Count |
|---|---|
| Enzymes in Biopython | 1088 |
| Different recognition sites | 618 |
| Repeated enzymes | 470 |
| Enzymes that read GATC | 13 |
| Groups after also comparing cut positions | 686 |

![10 most repeated restriction sites](top_sites.png)

Results are from Biopython 1.89 and Python 3.15.3. Other versions may give different numbers.

## How it works

1. Load all enzymes from `Bio.Restriction`.
2. Group them by recognition site.
3. Compare cut positions within each site (unknown positions count as one pattern).
4. Save a table of all sites to `enzyme_groups.csv`.
5. Draw a bar chart of the 10 most repeated sites.

## How to run

```
pip install biopython matplotlib
python project.py
```

## Limitation

Enzymes that read the same site are not always interchangeable. Some cut at a different position or react differently to DNA methylation. This program compares recognition sites and cut positions, not methylation.

## Tools

Python, Biopython, Matplotlib
