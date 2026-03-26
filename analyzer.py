from datetime import date
from pyxirr import xirr
import json


def analyze_portfolio(parsed_data):
    result = {
        "investor_name": parsed_data.get("investor_name"),
        "pan": parsed_data.get("pan"),
        "analysis_date": date.today().strftime("%d-%b-%Y"),
        "funds": [],
        "portfolio_summary": {},
    }

    today = date.today()

    for fund in parsed_data.get("funds", []):
        transactions = fund.get("transactions", [])

        if not transactions:
            continue

        total_invested = 0.0
        total_redeemed = 0.0
        cash_flows = []

        for trans in transactions:
            amount = trans.get("amount", 0)
            trans_type = trans.get("type", "")
            trans_date_str = trans.get("date", "")

            try:
                trans_date = parse_date(trans_date_str)
            except:
                continue

            if trans_type in ["Purchase", "SIP"]:
                if amount and amount > 0:
                    total_invested += amount
                    cash_flows.append((trans_date, -amount))
            elif trans_type in ["Redemption", "Switch Out"]:
                if amount and amount > 0:
                    total_redeemed += amount
                    cash_flows.append((trans_date, amount))

        last_transaction = transactions[-1]
        closing_units = last_transaction.get("balance", 0) or 0
        last_nav = last_transaction.get("nav", 0) or 0
        current_value = closing_units * last_nav

        if closing_units > 0 and last_nav > 0:
            cash_flows.append((today, current_value))

        xirr_value = None
        if len(cash_flows) >= 2:
            try:
                xirr_value = xirr(cash_flows)
                if xirr_value is not None:
                    xirr_value = round(xirr_value * 100, 2)
            except:
                xirr_value = None

        absolute_return_pct = 0.0
        if total_invested > 0:
            absolute_return_pct = (
                (current_value - total_invested + total_redeemed) / total_invested
            ) * 100

        fund_analysis = {
            "fund_name": fund.get("fund_name"),
            "folio": fund.get("folio"),
            "total_invested": round(total_invested, 2),
            "total_redeemed": round(total_redeemed, 2),
            "closing_units": round(closing_units, 3),
            "last_nav": round(last_nav, 2),
            "current_value": round(current_value, 2),
            "absolute_return_pct": round(absolute_return_pct, 2),
            "xirr_pct": xirr_value,
            "transaction_count": len(transactions),
            "transactions": transactions,
        }
        result["funds"].append(fund_analysis)

    total_portfolio_invested = sum(f["total_invested"] for f in result["funds"])
    total_portfolio_value = sum(f["current_value"] for f in result["funds"])
    total_portfolio_redeemed = sum(f["total_redeemed"] for f in result["funds"])

    overall_absolute_return_pct = 0.0
    if total_portfolio_invested > 0:
        overall_absolute_return_pct = (
            (
                total_portfolio_value
                + total_portfolio_redeemed
                - total_portfolio_invested
            )
            / total_portfolio_invested
        ) * 100

    result["portfolio_summary"] = {
        "total_invested": round(total_portfolio_invested, 2),
        "total_current_value": round(total_portfolio_value, 2),
        "total_redeemed": round(total_portfolio_redeemed, 2),
        "overall_absolute_return_pct": round(overall_absolute_return_pct, 2),
        "total_funds": len(result["funds"]),
    }

    return result


def parse_date(date_str):
    parts = date_str.replace("-", " ").split()
    day = int(parts[0])
    month_map = {
        "Jan": 1,
        "Feb": 2,
        "Mar": 3,
        "Apr": 4,
        "May": 5,
        "Jun": 6,
        "Jul": 7,
        "Aug": 8,
        "Sep": 9,
        "Oct": 10,
        "Nov": 11,
        "Dec": 12,
    }
    month = month_map.get(parts[1], 1)
    year = int(parts[2])
    return date(year, month, day)


if __name__ == "__main__":
    from parser import parse_cams_pdf

    parsed = parse_cams_pdf(r"C:\Users\kapil\Desktop\PortfolioX\uploads\mock_cams.pdf")
    result = analyze_portfolio(parsed)
    print(json.dumps(result, indent=2))
