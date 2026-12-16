import os
from firecrawl import Firecrawl
from schemas import *

def init_firecrawl():
    api_key = os.getenv("FIRECRAWL_API_KEY")
    app = Firecrawl(api_key=api_key)
    return app

    
def scrapePage(url:str) -> str:
    app = init_firecrawl()
    result = app.scrape(url, formats=["markdown"])

    if not result.markdown or not result.markdown.strip():
        raise RuntimeError(f"No page content returned for {url}")

    return result.markdown


def searchWeb(question:str, limit:int=3) -> list[SearchResult]:
    app = init_firecrawl()
    results = app.search(
        query=question,
        limit=limit
    )

    result_items = [  
        SearchResult(
            research_question=question,
            title=item.title,
            url=item.url,
            description=item.description,
        )
        for item in results.web or []
        if item.url
    ]

    return result_items


def scrapeSources(sources: list[DiscoveredSource], max_pages:int = 5) -> list[DiscoveredSource]:
    if max_pages < 1:
        raise ValueError("max_pages must be at least 1.")
    
    scraped_sources = []

    for source in sources[:max_pages]:
        print(f"Scraping: {source.url}")
        try:
            markdown = scrapePage(source.url)
            scraped = ScrapedSource( **source.model_dump(), markdown=markdown)
        except Exception as e:
            print(f"  Failed: {type(e).__name__}")

            scraped = ScrapedSource(
                **source.model_dump(),
                error=f"{type(e).__name__}: {e}",
            )
        scraped_sources.append(scraped)
    return scraped_sources



def discoverSources(brief: BusinessBrief, results_per_question:int=3) -> list[DiscoveredSource]:
    sources_by_url:dict[str, DiscoveredSource] = {}

    for question in brief.research_questions:
        print(f"searching question: {question}")
        results = searchWeb(question,limit=results_per_question)

        for result in results:
            url = result.url.split("#",1)[0].rstrip("/")
  
            if url not in sources_by_url:
                sources_by_url[url] = DiscoveredSource(
                    url=url,
                    title=result.title,
                    description=result.description,
                )
            source = sources_by_url[url]
     
            if question not in source.research_questions:
                source.research_questions.append(question)

    return list(sources_by_url.values())