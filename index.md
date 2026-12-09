---
title: Home
layout: research
permalink: /
---

# Gene expression in prostate cancer

I’m Yihao Chen, a student in GEN220. I’m interested in how RNA sequencing can help us understand differences between tumor samples. My class project compares **primary prostate tumors** with *metastatic castration-resistant prostate cancer*, or mCRPC.

![Expression heatmap of 12 variable genes across 619 primary and 138 mCRPC biopsies](images/pcta-expression-heatmap.png)

*Each column is one retained biopsy. Color shows expression relative to the average for each gene.*

## The project

I used published bulk RNA sequencing profiles from the [Prostate Cancer Transcriptome Atlas](https://zenodo.org/records/5546618). I matched expression profiles to sample annotations, kept one eligible biopsy per patient within each study, and compared the two groups. I repeated the analysis after dropping each study in turn to see which results depended on a single source.

| Cohort | Biopsies | Studies |
| --- | ---: | ---: |
| Primary prostate tumors | 619 | 3 |
| mCRPC | 138 | 4 |
| Total | 757 | 7 |

## Explore the site

- [Project overview](about.html) explains the research question, workflow and main findings.
- [Data summaries](data.html) shows sample counts and leave-one-study-out results calculated from the project’s TSV files.

To regenerate the data page from the two input tables, run:

```bash
python3 make_table.py
```
