import json
from pathlib import Path

from check_steup import checkSetup
from extractor import extractEvidence
from parser import parse_prompt
from researcher import *
from schemas import *



def testUrlScrape():
    url = "https://www.opticsplanet.com/sme-brand.html"

    markdown = scrapePage(url)

    output_path = Path("sample_page.md")
    output_path.write_text(markdown, encoding="utf-8")

    print(f"Scraped: {url}")
    print(f"Saved to: {output_path.resolve()}")
    print("\nPreview:\n")
    print(markdown[:1000])


def testParser():
    sample_prompt = """
    I run a small bakery in Dhaka.
    I'm thinking about launching a weekly subscription for
    high-protein breakfast boxes aimed at office workers.

    I can invest BDT 50,000 and use my existing kitchen.
    I want to reach BDT 20,000 in monthly profit within 3 months.
    I haven't decided on pricing yet.
    """

    brief = parse_prompt(sample_prompt)
    print(brief.model_dump_json(indent=2))


def testPromptToSearch(max_result=3):   # search per question
    prompt = """
    I run a small bakery in Dhaka.
    I want to launch weekly high-protein breakfast boxes
    for office workers.

    My budget is BDT 50,000.
    My goal is BDT 20,000 monthly profit within 3 months.
    Pricing is undecided.
    """

    brief = parse_prompt(prompt)
    sources = discoverSources(
        brief,
        results_per_question=max_result,
    )
    Path("discovered_sources.json").write_text(
        json.dumps(
            [source.model_dump(mode="json") for source in sources],
            indent=2,
            ensure_ascii=False,
        ),
        encoding="utf-8",
    )

    print(f"\nFound {len(sources)} unique URLs.")

    for index, source in enumerate(sources, start=1):
        print(f"\n{index}. {source.title}")
        print(f"   {source.url}")
        print(
            f"   Matched {len(source.research_questions)} question(s)"
        )

    print("\nSaved to discovered_sources.json")


def testScraping(max_page=5):
    saved_data = json.loads(
        Path("discovered_sources.json").read_text(encoding="utf-8")
    )

    sources = [
        DiscoveredSource.model_validate(item)
        for item in saved_data
    ]

    if not sources:
        raise RuntimeError("No discovered sources. Run researcher.py first.")

    scraped = scrapeSources(sources, max_pages=max_page)

    Path("scraped_sources.json").write_text(
        json.dumps(
            [source.model_dump(mode="json") for source in scraped],
            indent=2,
            ensure_ascii=False,
        ),
        encoding="utf-8",
    )

    succeeded = sum(source.error is None for source in scraped)
    failed = len(scraped) - succeeded

    print(f"\nSucceeded: {succeeded}")
    print(f"Failed: {failed}")
    print("Saved to scraped_sources.json")


def testEvidence():
    saved_data = json.loads(
        Path("scraped_sources.json").read_text(encoding="utf-8")
    )

    sources = [
        ScrapedSource.model_validate(item)
        for item in saved_data
    ]
    all_items = []
    outcomes = []

    successful_sources = [
    source
    for source in sources
    if not source.error and source.markdown
    ]

    for source in successful_sources[:1]:
        if source.error or not source.markdown:
            outcomes.append({
                "url": source.url,
                "status": "scrape_failed",
                "evidence_count": 0,
                "error": source.error or "Empty content",
            })
            continue

        print(f"\nExtracting from: {source.url}")

        try:
            batch = extractEvidence(source)
        except Exception as exc:
            print(f"Extraction failed: {type(exc).__name__}")

            outcomes.append({
                "url": source.url,
                "status": "extraction_failed",
                "evidence_count": 0,
                "error": str(exc),
            })
            continue

        all_items.extend(batch.items)

        outcomes.append({
            "url": source.url,
            "status": (
                "evidence_found" if batch.items
                else "no_accepted_evidence"
            ),
            "evidence_count": len(batch.items),
            "error": None,
        })

        print(f"Accepted findings: {len(batch.items)}")

    combined = EvidenceBatch(items=all_items)

    Path("evidence.json").write_text(
        combined.model_dump_json(indent=2),
        encoding="utf-8",
    )

    Path("extraction_outcomes.json").write_text(
        json.dumps(outcomes, indent=2, ensure_ascii=False),
        encoding="utf-8",
    )

    print(f"\nTotal accepted findings: {len(all_items)}")
    print("Saved evidence.json and extraction_outcomes.json")




if __name__ == "__main__":
    checkSetup()
    # testPromptToSearch(max_result=4)
    # testScraping(max_page=10)
    testEvidence()