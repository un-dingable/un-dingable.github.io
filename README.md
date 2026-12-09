# GEN220 Homework 6

This repository contains the course website for Yihao Chen’s PCTA project. The target GitHub Pages address is [un-dingable.github.io](https://un-dingable.github.io/) after publication from `un-dingable/un-dingable.github.io`.

## Files

| Path | Purpose |
| --- | --- |
| `index.md` | Markdown home page with a project introduction, heatmap and links. |
| `about.html` | Hand-written HTML project page. |
| `make_table.py` | Python script that generates the data summaries. |
| `data.md` | Generated Markdown page served as `data.html`. |
| `data/study_sample_counts.tsv` | Aggregate PCTA biopsy counts by source study and group. |
| `data/sensitivity_summary.tsv` | Sample counts, rank correlations and significance counts for each study omission. |
| `images/` | Figures from the project, including the heatmap, volcano plot and Hallmark enrichment plot. |
| `_config.yml` and `_layouts/research.html` | Jekyll configuration and shared Markdown page layout. |
| `assets/site.css` | Shared visual styles for the site. |

## Re-create the data page

The two input tables are included in `data/`. They contain aggregate results derived from the [public Prostate Cancer Transcriptome Atlas release](https://zenodo.org/records/5546618), described by [Bolis et al.](https://doi.org/10.1038/s41467-021-26840-5). With Python 3 installed, run this from the repository root:

```bash
python3 make_table.py
```

The script uses the Python standard library and rewrites `data.md` from the TSV files.

## Publish on GitHub Pages

1. Create the public repository `un-dingable.github.io` in the `un-dingable` account. For a new repository, leave the initialization options unchecked when uploading this complete source folder.
2. Upload the contents of this folder to the repository root on `main`, including `_layouts`, `assets`, `data` and `images`.
3. In **Settings → Pages**, select **Deploy from a branch**, choose **main** and **/ (root)**, then save.
4. Once the build succeeds, open the home page and check **Project** and **Data**. Submit the live website URL and the repository URL in Canvas.

[GitHub Pages publishing guide](https://docs.github.com/en/pages/quickstart)
