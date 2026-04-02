# Lead Qualifier — Claude AI (Python)

A minimal Python script that qualifies sales leads using the Anthropic Claude API. Sends lead data → gets back a score (Hot/Warm/Cold), reasoning, and a personalized follow-up message.

---

## Project Structure

```
lead_qualifier/
├── main.py       # Main logic — runs the qualification
├── prompt.py     # System prompt + user prompt builder
├── data.py       # Hardcoded sample leads
├── requirements.txt
└── README.md
```

---

## Setup

### 1. Install dependencies

```bash
pip install anthropic
```

Or with a requirements file:

```bash
pip install -r requirements.txt
```

### 2. Set your API key

```bash
export ANTHROPIC_API_KEY=your_api_key_here
```

> Get your key at: https://console.anthropic.com

### 3. Run the script

```bash
python main.py
```

---

## Sample Output

```json
{
  "lead": {
    "name": "John",
    "email": "john@example.com",
    "business_type": "E-commerce",
    "monthly_revenue": "50000",
    "challenge": "Struggling to scale ads profitably"
  },
  "qualification": {
    "score": "Hot",
    "reasoning": "High monthly revenue of $50k signals a serious, established business. E-commerce is a strong fit for performance marketing coaching, and the challenge (scaling ads profitably) is specific, urgent, and directly solvable.",
    "message": "Hey John, scaling ad profitability at your revenue level is 100% solvable with the right system. We've helped e-commerce brands in your exact position improve ROAS significantly within 60 days. Let's set up a quick call to see if we're a fit."
  }
}
```

---

## Bonus

Results are automatically saved to a timestamped JSON file (`results_YYYYMMDD_HHMMSS.json`) in the same directory.
