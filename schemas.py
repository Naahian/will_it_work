from pydantic import BaseModel, Field
from typing import Literal


class SearchResult(BaseModel):
    research_question: str
    url: str
    title: str | None = None
    description: str | None = None


class DiscoveredSource(BaseModel):
    url: str
    research_questions: list[str] = Field(default_factory=list)
    title: str | None = None
    description: str | None = None


class ScrapedSource(DiscoveredSource):
    markdown: str | None = None
    error: str | None = None



class EvidenceItem(BaseModel):
    claim: str = Field(
        description="One specific finding supported by the source."
    )

    source_url: str = Field(
        description="The URL of the page supporting the claim."
    )

    supporting_quote: str = Field(
        description="A short, exact quote from the scraped content."
    )

    date: str | None = Field(
        default=None,
        description=(
            "Source publication or update date in YYYY-MM-DD format, "
            "if explicitly available; otherwise null."
        ),
    )

    sentiment: Literal[
        "positive", "negative", "neutral", "mixed"
    ] = Field(
        description=(
            "Whether the finding supports or challenges the proposal, "
            "or is neutral or mixed."
        )
    )

    signal_type: Literal[
        "competitor_launch",
        "pricing",
        "customer_review",
        "demand",
        "failure_postmortem",
        "other",
    ]

    research_question: str = Field(
        description="The supplied research question this finding addresses."
    )


class EvidenceBatch(BaseModel):
    items: list[EvidenceItem] = Field(default_factory=list)



class BusinessBrief(BaseModel):
    proposal:str = Field(
        description="The feature, product or business change being proposed"
    )
    
    business_context: str = Field(
        description="What the business does, based only on the owner's prompt."
    )

    target_customers: str | None = Field(
        default=None,
          description="The intended customers, if provided."
    )
    
    geography: str | None = Field(
        default=None,
        description="The target location or market, if provided."
    )

    constraints: list[str] = Field(
        default_factory=list,
        description="Explicit limits such as budget, staff, or timeline."
    )

    success_definition: str | None = Field(
        default=None,
        description="The owner's stated definition of success."
    )

    financial_assumptions: list[str] = Field(
        default_factory=list,
        description="Explicit prices, costs, sales estimates, or margin assumptions."
    )

    missing_information: list[str] = Field(
        default_factory=list,
        description="Information needed to assess viability that was not provided."
    )

    research_questions: list[str] = Field(
        min_length=3,
        max_length=5,
        description="Three to five specific questions to research externally."
    )