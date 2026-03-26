import requests
import json
from dotenv import load_dotenv
import os

load_dotenv()

GROQ_API_KEY = os.getenv("GROQ_API_KEY")
API_URL = "https://api.groq.com/openai/v1/chat/completions"
MODEL = "llama-3.3-70b-versatile"

SYSTEM_PROMPT = """You are an expert Indian mutual fund portfolio advisor. Analyze the given portfolio and provide insights in exactly this JSON format (no extra text, no markdown, just raw JSON):
{
  "overall_health": "Good/Average/Poor",
  "health_score": 72,
  "summary": "2-3 sentence overall portfolio assessment",
  "fund_insights": [
    {
      "fund_name": "...",
      "rating": "Strong/Average/Underperforming",
      "insight": "One sentence insight about this fund's performance"
    }
  ],
  "overlap_warning": "Note about portfolio concentration or diversification",
  "top_recommendation": "Single most important action the investor should take",
  "rebalancing_suggestions": [
    "Suggestion 1",
    "Suggestion 2",
    "Suggestion 3"
  ]
}"""


def generate_ai_analysis(enriched_data):
    try:
        portfolio_summary = enriched_data.get("portfolio_summary", {})
        investor_name = enriched_data.get("investor_name", "Unknown")
        total_invested = portfolio_summary.get("total_invested", 0)
        total_current_value = portfolio_summary.get("total_current_value", 0)
        overall_return = portfolio_summary.get("overall_absolute_return_pct", 0)

        summary_parts = [
            f"Investor: {investor_name}",
            f"Total Invested: ₹{total_invested}",
            f"Current Value: ₹{total_current_value}",
            f"Overall Return: {overall_return}%",
            "",
            "Fund-wise breakdown:",
        ]

        for fund in enriched_data.get("funds", []):
            fund_name = fund.get("fund_name", "Unknown")
            fund_invested = fund.get("total_invested", 0)
            fund_value = fund.get("current_value", 0)
            xirr = fund.get("xirr_pct", "N/A")
            live_nav = fund.get("live_nav", "N/A")
            summary_parts.append(
                f"- {fund_name}: Invested ₹{fund_invested}, Current Value ₹{fund_value}, XIRR {xirr}%, Live NAV ₹{live_nav}"
            )

        summary_text = "\n".join(summary_parts)

        headers = {
            "Authorization": f"Bearer {GROQ_API_KEY}",
            "Content-Type": "application/json",
        }

        payload = {
            "model": MODEL,
            "messages": [
                {"role": "system", "content": SYSTEM_PROMPT},
                {"role": "user", "content": summary_text},
            ],
        }

        response = requests.post(API_URL, headers=headers, json=payload, timeout=30)

        if response.status_code == 200:
            result = response.json()
            content = (
                result.get("choices", [{}])[0].get("message", {}).get("content", "")
            )

            try:
                parsed = json.loads(content.strip())
                return parsed
            except json.JSONDecodeError:
                return {"error": "Failed to parse AI response"}
        else:
            return {"error": "AI API request failed"}

    except Exception as e:
        print("AI error:", str(e))
        return {"error": "AI analysis unavailable"}


if __name__ == "__main__":
    import json
    from parser import parse_cams_pdf
    from analyzer import analyze_portfolio
    from nav_fetcher import enrich_with_live_nav

    parsed = parse_cams_pdf(r"C:\Users\kapil\Desktop\PortfolioX\uploads\mock_cams.pdf")
    analyzed = analyze_portfolio(parsed)
    enriched = enrich_with_live_nav(analyzed)
    result = generate_ai_analysis(enriched)
    print(json.dumps(result, indent=2))
