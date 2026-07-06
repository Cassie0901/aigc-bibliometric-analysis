# AIGC Bibliometric Analysis

This repository presents a bibliometric and knowledge-map analysis of AIGC-related research based on Web of Science records from 2022 to 2026. It focuses on publication trends, keyword bursts, keyword co-occurrence, clustering, timeline views, and collaboration networks among countries, institutions, and authors.

## Public Data Boundary

Raw Web of Science export records are not included because they may contain database-provided metadata and author contact information. This public repository keeps only:

- aggregate result tables,
- final figures,
- Gephi-ready node/edge tables,
- a sanitized CiteSpace configuration sample,
- lightweight scripts that reproduce selected charts from aggregate data.

## Project Structure

```text
aigc-bibliometric-analysis/
├── README.md
├── LICENSE
├── requirements.txt
├── citespace/
│   └── citespace_config_sample.json
├── data/
│   ├── raw/
│   │   └── README.md
│   └── processed/
│       └── README.md
├── figures/
│   ├── 图1_AIGC关键词共现网络图.png
│   ├── 图2_AIGC关键词聚类图.png
│   ├── 图3_AIGC关键词时间线图.png
│   ├── 图4_AIGC关键词突现图.png
│   ├── 图5_AIGC年度发文趋势图.png
│   ├── 图6_AIGC国家地区合作网络图.png
│   ├── 图7_AIGC机构合作网络图.png
│   └── 图8 AIGC作者合作网络图.png
├── gephi/
│   ├── author_edges_for_gephi.csv
│   ├── author_nodes_for_gephi.csv
│   ├── country_edges_clean_for_gephi.csv
│   ├── country_nodes_clean_for_gephi.csv
│   ├── institution_edges_for_gephi.csv
│   └── institution_nodes_for_gephi.csv
├── results/
│   ├── AIGC_annual_publications.csv
│   └── AIGC_keyword_bursts_corrected.csv
└── src/
    └── visualize_results.py
```

## Environment Setup

```bash
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
```

## Reproduce Lightweight Figures

The full bibliometric workflow depends on desktop tools such as CiteSpace, VOSviewer, and Gephi. For a lightweight reproducibility check, regenerate selected charts from aggregate CSV files:

```bash
python src/visualize_results.py
```

This creates:

```text
figures/reproduced_annual_publications.png
figures/reproduced_keyword_bursts.png
```

## Result Highlights

### Annual Publication Trend

![Annual publication trend](figures/图5_AIGC年度发文趋势图.png)

### Keyword Co-occurrence Network

![Keyword co-occurrence network](figures/图1_AIGC关键词共现网络图.png)

### Keyword Timeline

![Keyword timeline](figures/图3_AIGC关键词时间线图.png)

### Collaboration Networks

![Country collaboration network](figures/图6_AIGC国家地区合作网络图.png)

![Institution collaboration network](figures/图7_AIGC机构合作网络图.png)

![Author collaboration network](figures/图8 AIGC作者合作网络图.png)

## Methodology

1. Retrieve AIGC-related records from Web of Science.
2. Import records into CiteSpace for keyword co-occurrence, cluster, timeline, and burst analysis.
3. Export collaboration network data for Gephi.
4. Visualize country, institution, and author collaboration networks.
5. Summarize trends and major knowledge clusters using aggregate outputs.

## Tools

- CiteSpace
- VOSviewer
- Gephi
- Python
- pandas
- matplotlib

## Resume Description

AIGC bibliometric analysis: analyzed 1,577 English Web of Science records from 2022 to 2026 using CiteSpace, VOSviewer, Gephi, and Python; produced publication trend, keyword co-occurrence, burst detection, cluster/timeline, and collaboration-network visualizations.
