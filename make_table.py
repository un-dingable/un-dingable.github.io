#!/usr/bin/env python3
"""Summarize the project's aggregate TSV files as a GitHub Pages document."""

import csv
from pathlib import Path


ROOT = Path(__file__).resolve().parent


def read_tsv(filename):
    with (ROOT / "data" / filename).open(encoding="utf-8", newline="") as handle:
        return list(csv.DictReader(handle, delimiter="\t"))


def markdown_table(headers, rows):
    def format_row(row):
        return "| " + " | ".join(str(value) for value in row) + " |"

    return "\n".join([
        format_row(headers),
        format_row([":---"] + ["---:"] * (len(headers) - 1)),
        *(format_row(row) for row in rows),
    ])


def main():
    counts = read_tsv("study_sample_counts.tsv")
    omissions = read_tsv("sensitivity_summary.tsv")

    count_rows = []
    for row in sorted(counts, key=lambda item: item["Study"]):
        primary = int(row["Primary"])
        metastatic = int(row["MetastaticCRPC"])
        count_rows.append((row["Study"], primary, metastatic, primary + metastatic))

    total_primary = sum(row[1] for row in count_rows)
    total_metastatic = sum(row[2] for row in count_rows)
    count_rows.append(("**Total**", total_primary, total_metastatic,
                       total_primary + total_metastatic))

    ranked_runs = sorted(omissions, key=lambda row: float(row["DeltaCorrelation"]))
    sensitivity_rows = [
        (row["OmittedStudy"], row["Primary"], row["MetastaticCRPC"],
         f'{float(row["DeltaCorrelation"]):.3f}',
         f'{int(row["SignificantGenes"]):,}', f'{int(row["SignificantPathways"]):,}')
        for row in ranked_runs
    ]
    most_influential = sensitivity_rows[0]

    sections = [
        "---\ntitle: Data summaries\nlayout: research\n---",
        "# Cohort counts and sensitivity analysis",
        "These tables summarize project results from the public "
        "[Prostate Cancer Transcriptome Atlas](https://zenodo.org/records/5546618). "
        "The Python script reads two aggregate TSV files in this repository.",
        "## Biopsies retained by source study",
        f"The project retained {total_primary} primary samples and {total_metastatic} "
        f"mCRPC samples across {len(counts)} studies. Each study contributed to one group.",
        markdown_table(("Study", "Primary", "mCRPC", "Total"), count_rows),
        "## Leave-one-study-out results",
        "Each row summarizes the comparison after excluding the named study. "
        "The correlation compares gene effect ranks with the full analysis. "
        "Significant results have a false discovery rate below 0.05.",
        markdown_table(("Omitted study", "Primary retained", "mCRPC retained", "Spearman ρ",
                        "Significant genes", "Significant gene sets"), sensitivity_rows),
        f"Omitting {most_influential[0]} produced the lowest rank correlation "
        f"({most_influential[3]}) and left {most_influential[1]} primary samples.",
        "## Hallmark results across study omissions",
        "![Selected stable Hallmark gene sets. E2F targets and G2/M checkpoint are enriched "
        "toward mCRPC. Androgen response is enriched toward primary tumors.]"
        "(images/pcta-hallmark.png)",
        "The highlighted Hallmark sets kept their enrichment direction and met the "
        "significance threshold in every omission run.",
    ]
    (ROOT / "data.md").write_text("\n\n".join(sections) + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
