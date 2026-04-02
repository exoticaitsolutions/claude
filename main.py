import json
import os
from datetime import datetime
import anthropic

from data import leads
from prompt import SYSTEM_PROMPT, build_user_prompt


def qualify_lead(client: anthropic.Anthropic, lead: dict) -> dict:
    """Send a lead to Claude and return structured qualification result."""
    response = client.messages.create(
        model="claude-sonnet-4-20250514",
        max_tokens=1000,
        system=SYSTEM_PROMPT,
        messages=[
            {"role": "user", "content": build_user_prompt(lead)}
        ]
    )

    raw = response.content[0].text.strip()

    # Strip markdown fences if present (safety net)
    if raw.startswith("```"):
        raw = raw.split("```")[1]
        if raw.startswith("json"):
            raw = raw[4:]
        raw = raw.strip()

    result = json.loads(raw)
    return result


def main():
    api_key = os.environ.get("ANTHROPIC_API_KEY")
    if not api_key:
        raise EnvironmentError("ANTHROPIC_API_KEY environment variable not set.")

    client = anthropic.Anthropic(api_key=api_key)

    all_results = []

    for lead in leads:
        print(f"\n{'='*50}")
        print(f"Processing lead: {lead['name']} ({lead['email']})")
        print(f"{'='*50}")

        result = qualify_lead(client, lead)

        output = {
            "lead": lead,
            "qualification": result
        }
        all_results.append(output)

        print(json.dumps(output, indent=2))

    # Bonus: Save to JSON file
    timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
    output_file = f"results_{timestamp}.json"

    with open(output_file, "w") as f:
        json.dump(all_results, f, indent=2)

    print(f"\n✅ Results saved to {output_file}")


if __name__ == "__main__":
    main()
