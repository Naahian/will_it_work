from extractor import extractEvidence
from researcher import discoverSources, scrapeSources
from schemas import BusinessBrief, EvidenceItem
import traceback


def crawl(brief: BusinessBrief, results_per_question:int=3, max_pages:int=5) -> list[EvidenceItem]:
    evidence: list[EvidenceItem] = []
    seen: set[tuple[str, str]] = set()
    # search    
    sources = discoverSources(
        brief,
        results_per_question=results_per_question,
    )
    if not sources:
        print("No sources discovered.")
        return []
    # scrape
    scraped_sources = scrapeSources(
        sources,
        max_pages=max_pages,
    )    

    # gather evidence
    for source in scraped_sources:
        if source.error or not source.markdown:
            continue
        print(f"Extracting: {source.url}")

        try:
            print("Source type:", type(source).__name__)

            batch = extractEvidence(source)

        except Exception:
            traceback.print_exc()
            continue

        # filter evidence
        for item in batch.items:
            # Remove duplicate claims from the same source.
            key = (item.source_url, " ".join(item.claim.casefold().split()))
            if (key in seen): continue
            seen.add(key)

            evidence.append(item)

    print(f"Research complete: {len(evidence)} findings")
    return evidence