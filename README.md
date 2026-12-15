# will_it_work
![Python](https://img.shields.io/badge/Python-3776AB?style=flat&logo=python&logoColor=white)
![LangChain](https://img.shields.io/badge/LangChain-1C3C3C?style=flat&logo=langchain&logoColor=white)
![ChromaDB](https://img.shields.io/badge/ChromaDB-FF6B6B?style=flat&logo=chroma&logoColor=white)
![Firecrawl](https://img.shields.io/badge/Firecrawl-F2552F?style=flat&logo=firecrawl&logoColor=white)

an agentic system for sme planning to analize whether a new feature or product or change will likely be profitable or fail.

## Agent Descriptions
### Root Agent — Prompt Parser & Curator
A Python function parse_prompt() that uses Gemini to extract a structured brief from the SME owner's prompt — what's proposed, constraints, success definition — plus 3–5 research questions. At the end, summarize() reads the Status Report and curates a Go / No-Go / Validate-First verdict with top reasons and risks.

### Agent 1 — Market Researcher
A Python function crawl() that calls the Firecrawl SDK directly (no MCP wrapper) to scrape external evidence — competitor launches, pricing, reviews, demand signals, failure post-mortems. Returns a list of structured evidence items {claim, source_url, date, sentiment, signal_type}. No streaming — batch handoff to Agent 2.

### Agent 2 — Viability Analyst
A Python function analyze() that loops over the evidence list, queries ChromaDB (one collection to start, external market data), and asks Gemini to score each item on {confidence, direction, novelty}. Aggregates into a Status Report and writes it to report.json. Internal company data collection added later once the first works.


## Simplified Architecture
```txt
User prompt
    │
    ▼
[parse_prompt()]  ← Gemini: extract brief + research questions
    │
    ▼
[crawl()]         ← Firecrawl SDK: returns list[evidence_item]
    │
    ▼
[analyze()]       ← for each item: ChromaDB query + Gemini scoring
    │                writes report.json
    ▼
[summarize()]     ← Gemini: reads report.json → Go/No-Go/Validate-First
    │
    ▼
Final answer to user
```
