import json
from pathlib import Path

from check_steup import checkSetup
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


def testPromptToScrape():   # search per question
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
        results_per_question=3,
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


def testScraping():
    saved_data = json.loads(
        Path("discovered_sources.json").read_text(encoding="utf-8")
    )

    sources = [
        DiscoveredSource.model_validate(item)
        for item in saved_data
    ]

    if not sources:
        raise RuntimeError("No discovered sources. Run researcher.py first.")

    scraped = scrapeSources(sources, max_pages=5)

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




if __name__ == "__main__":
    checkSetup()
    testScraping()
