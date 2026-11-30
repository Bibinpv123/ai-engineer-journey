# week1/validate.py
import csv
from datetime import date

import pandas as pd
from pydantic import BaseModel, Field, ValidationError, field_validator


class Product(BaseModel):
    name: str = Field(min_length=1)
    category: str
    price: float = Field(gt=0)
    launched: date

    @field_validator("category")
    @classmethod
    def clean_category(cls, v: str) -> str:
        return v.strip().lower()


valid: list[Product] = []
report: list[str] = []
with open("week1/products.csv") as f:
    for line_no, row in enumerate(csv.DictReader(f), start=2):
        try:
            valid.append(Product.model_validate(row))
        except ValidationError as e:
            problems = "; ".join(f"{err['loc'][0]}: {err['msg']}" for err in e.errors())
            report.append(f"row {line_no}: {problems}")

print(f"{len(valid)} valid, {len(report)} invalid")
print("\n".join(report))
print(Product.model_json_schema())   # the JSON Schema — you will reuse this idea for LLM tools

df = pd.DataFrame([p.model_dump() for p in valid])
print(df.head())
print(df.groupby("category")["price"].mean().round(2))

# run: uv run python week1/validate.py
