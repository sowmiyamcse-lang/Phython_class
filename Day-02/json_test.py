import json
from pathlib import Path
import llm

MODEL_ID = "groq/openai/gpt-oss-120b"
TICKETS_PATH = Path(__file__).parent / "tickets.json"

JSON_SYSTEM = (
    "Classify the customer support ticket into Billing, Technical, or Account.\n"
    "Examples:\n"
    'Ticket: "I need a refund for an accidental renewal." -> {"category": "Billing"}\n'
    'Ticket: "The export button throws a 500 error in Chrome." -> {"category": "Technical"}\n'
    'Ticket: "I forgot my password and cannot sign in." -> {"category": "Account"}\n\n'
    'Respond ONLY with valid JSON in this exact format: {"category": "<label>"}'
)


def main() -> None:
    model = llm.get_model(MODEL_ID)
    tickets = json.loads(TICKETS_PATH.read_text(encoding="utf-8"))
    valid_json_count = 0

    print("=== JSON Template Test ===")
    for ticket in tickets:
        raw = model.prompt(
            ticket["text"], system=JSON_SYSTEM, temperature=0
        ).text().strip()
        try:
            parsed = json.loads(raw)
            is_valid = isinstance(parsed, dict) and isinstance(parsed.get("category"), str)
        except json.JSONDecodeError:
            is_valid = False

        if is_valid:
            valid_json_count += 1
        print(f"Ticket {ticket['id']}: Valid JSON={is_valid} | Raw={raw}")

    print(f"\nValid JSON Score: {valid_json_count}/{len(tickets)}")


if __name__ == "__main__":
    main()
