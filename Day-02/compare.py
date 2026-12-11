import json
from pathlib import Path
import llm

MODEL_ID = "groq/openai/gpt-oss-120b"
TICKETS_PATH = Path(__file__).parent / "tickets.json"

ZERO_SHOT_SYSTEM = (
    "Classify the customer support ticket into exactly one category: "
    "Billing, Technical, or Account. Reply with only the category name."
)

FEW_SHOT_SYSTEM = (
    "Classify the customer support ticket into exactly one category: "
    "Billing, Technical, or Account. Reply with only the category name.\n\n"
    "Examples:\n"
    "Ticket: 'I need a refund for an accidental renewal.' -> Billing\n"
    "Ticket: 'The export button throws a 500 error in Chrome.' -> Technical\n"
    "Ticket: 'I forgot my password and cannot sign in.' -> Account"
)


def evaluate(model, tickets: list[dict], name: str, system_prompt: str) -> int:
    """Evaluate a prompting strategy against the labeled tickets."""
    score = 0
    print(f"=== {name} ===")
    for ticket in tickets:
        reply = model.prompt(
            ticket["text"], system=system_prompt, temperature=0
        ).text().strip()
        is_match = reply.lower() == ticket["label"].lower()
        if is_match:
            score += 1
        print(
            f"Ticket {ticket['id']}: Expected={ticket['label']} | "
            f"Got={reply} | Match={is_match}"
        )
    print(f"{name} Routing Score: {score}/{len(tickets)}\n")
    return score


def main() -> None:
    model = llm.get_model(MODEL_ID)
    tickets = json.loads(TICKETS_PATH.read_text(encoding="utf-8"))
    evaluate(model, tickets, "Zero-Shot", ZERO_SHOT_SYSTEM)
    evaluate(model, tickets, "Few-Shot", FEW_SHOT_SYSTEM)


if __name__ == "__main__":
    main()
