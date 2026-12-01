from pydantic import BaseModel, Field


class EmailFacts(BaseModel):
    company: str | None = Field(description="Company mentioned, if any")
    people: list[str] = Field(description="Names of people mentioned")
    dates: list[str] = Field(description="Dates or deadlines, as written")
    amounts: list[str] = Field(description="Money amounts with currency")
    intent: str = Field(description="One of: meeting, payment, complaint, offer, other")
