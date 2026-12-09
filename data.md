---
title: Data summaries
layout: research
---

# Cohort counts and sensitivity analysis

These tables summarize project results from the public [Prostate Cancer Transcriptome Atlas](https://zenodo.org/records/5546618). The Python script reads two aggregate TSV files in this repository.

## Biopsies retained by source study

The project retained 619 primary samples and 138 mCRPC samples across 7 studies. Each study contributed to one group.

| Study | Primary | mCRPC | Total |
| :--- | ---: | ---: | ---: |
| GSE118435 | 0 | 24 | 24 |
| GSE120741 | 91 | 0 | 91 |
| GSE126078 | 0 | 37 | 37 |
| PRJNA477449 | 31 | 0 | 31 |
| TCGA | 497 | 0 | 497 |
| phs000909 | 0 | 19 | 19 |
| phs000915 | 0 | 58 | 58 |
| **Total** | 619 | 138 | 757 |

## Leave-one-study-out results

Each row summarizes the comparison after excluding the named study. The correlation compares gene effect ranks with the full analysis. Significant results have a false discovery rate below 0.05.

| Omitted study | Primary retained | mCRPC retained | Spearman ρ | Significant genes | Significant gene sets |
| :--- | ---: | ---: | ---: | ---: | ---: |
| TCGA | 122 | 138 | 0.908 | 14,626 | 262 |
| phs000915 | 619 | 80 | 0.954 | 15,231 | 541 |
| GSE126078 | 619 | 101 | 0.982 | 15,632 | 324 |
| phs000909 | 619 | 119 | 0.985 | 15,372 | 312 |
| GSE118435 | 619 | 114 | 0.992 | 15,572 | 360 |
| GSE120741 | 528 | 138 | 0.995 | 15,594 | 352 |
| PRJNA477449 | 588 | 138 | 0.999 | 15,877 | 372 |

Omitting TCGA produced the lowest rank correlation (0.908) and left 122 primary samples.

## Hallmark results across study omissions

![Selected stable Hallmark gene sets. E2F targets and G2/M checkpoint are enriched toward mCRPC. Androgen response is enriched toward primary tumors.](images/pcta-hallmark.png)

The highlighted Hallmark sets kept their enrichment direction and met the significance threshold in every omission run.
