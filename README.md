# geo-citability-checker-lite

Lightweight, zero-dependency Python utility to evaluate whether an article or web page is structured for clean extraction and citation by generative AI search engines (ChatGPT Search, Perplexity, AI Overviews).

> **Want a full browser audit with live scoring, structural diagnostics & recommendations?**  
> Try the complete interactive version on **[AIANDIA GEO Citability Auditor](https://www.aiandia.com/en/applications/auditeur-citabilite-geo/)**.

## Features

- Checks structural signals favorable to Generative Engine Optimization (GEO): clear headings, concise lead definitions, structured bullet/numbered lists, and verifiable quantitative facts.
- Detects overly long, wall-of-text paragraphs that hinder passage retrieval.
- Produces a quick baseline readiness score (`0–100`) with actionable structural flags.
- Zero external dependencies (standard Python library only).

## Quick Start

    from geo_checker import audit_geo_readiness

    sample_markdown = """
    # What is Generative Engine Optimization (GEO)?

    Generative Engine Optimization (GEO) is the practice of structuring web content so large language models and AI answer engines can accurately extract, verify, and cite facts.

    - Use clear hierarchical headings (`#`, `##`).
    - Include concise definitions and concrete statistics (e.g., 42% faster retrieval).
    - Keep paragraphs under 120 words for clean passage chunking.
    """

    report = audit_geo_readiness(sample_markdown)
    print(report)

## Full Web Utility & More AI Tools

- **Interactive GEO Citability Auditor:** https://www.aiandia.com/en/applications/auditeur-citabilite-geo/
- **AIANDIA Web Utilities & Research:** https://www.aiandia.com/en/

## License

MIT License — This standalone CLI/library snippet is open-source. The full web application and user interface remain proprietary to AIANDIA.
