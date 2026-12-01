"""SchemaForge: deterministic executable reference pipeline."""

from __future__ import annotations

import math
import re


AMOUNT = re.compile(r"(?:[0-9]+|[0-9]{1,3}(?:,[0-9]{3})+)(?:\.[0-9]{1,2})?")

def run_pipeline(text: str) -> dict:
    invoice = re.search(r"Invoice\s+(\d+)", text, re.I)
    money = re.search(r"\b(EUR|USD|INR)\s*(\S+)", text, re.I)
    amount = None
    if money and AMOUNT.fullmatch(money.group(2)):
        parsed = float(money.group(2).replace(",", ""))
        if math.isfinite(parsed):
            amount = parsed

    fields = {
        "document_id": invoice.group(1) if invoice else None,
        "currency": money.group(1).upper() if money else None,
        "amount": amount,
    }
    return {
        "valid": all(value is not None for value in fields.values()),
        "fields": fields,
        "schema": "invoice-v2",
        "repairs": 0,
    }


if __name__ == "__main__":
    import json
    print(json.dumps(run_pipeline("Invoice 4431 total EUR 819.40"), indent=2))
