# will_it_work

an agentic system for sme planning to analize whether a new feature or product or change will likely be profitable or fail.

### Agent Descriptions (Short)
#### Root Agent — Curator & Orchestrator
Parses the SME owner's prompt into a structured decision brief (what's proposed, constraints, success definition), generates research questions, dispatches Agent 1, then reads the final Status Report and curates a Go / No-Go / Validate-First verdict with top reasons and risks.

#### Agent 1 — Market Researcher
Uses the Web Crawler MCP to scrape external evidence — competitor launches, pricing, reviews, demand signals, failure post-mortems — extracts structured claims with source/date/sentiment, and streams them one-by-one to Agent 2.

#### Agent 2 — Viability Analyst
Uses the VectorDB RAG MCP (dual namespace: internal company truth + external market benchmarks) to cross-check each streamed evidence item, scores confidence/direction/novelty, flags contradictions and capability gaps, and writes the structured Status Report via the Report MCP.
