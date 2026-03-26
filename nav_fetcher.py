import requests
import urllib.parse
import json
import time
from datetime import date
from pyxirr import xirr as calc_xirr


def search_fund(fund_name):
    query = fund_name.replace(" ", "+")
    url = f"https://api.mfapi.in/mf/search?q={urllib.parse.quote(query)}"
    try:
        response = requests.get(url, timeout=15)
        if response.status_code == 200:
            return response.json()
    except:
        pass
    return []


def get_latest_nav(scheme_code):
    url = f"https://api.mfapi.in/mf/{scheme_code}"
    try:
        response = requests.get(url, timeout=15)
        if response.status_code == 200:
            data = response.json()
            if data.get("data"):
                latest = data["data"][0]
                return {
                    "nav": float(latest.get("nav", 0)),
                    "date": latest.get("date", ""),
                }
    except:
        pass
    return None


def match_and_fetch_nav(fund_name):
    results = search_fund(fund_name)

    if not results:
        return None

    best_match = None

    for item in results:
        scheme_name = item.get("schemeName", "")
        scheme_lower = scheme_name.lower()

        if "growth" in scheme_lower and "direct" not in scheme_lower:
            best_match = {
                "scheme_code": item.get("schemeCode"),
                "scheme_name": scheme_name,
            }
            break

    if not best_match:
        for item in results:
            scheme_name = item.get("schemeName", "")
            if "growth" in scheme_name.lower():
                best_match = {
                    "scheme_code": item.get("schemeCode"),
                    "scheme_name": scheme_name,
                }
                break

    if not best_match:
        best_match = {
            "scheme_code": results[0]["schemeCode"],
            "scheme_name": results[0]["schemeName"],
        }

    nav_data = get_latest_nav(best_match["scheme_code"])

    if nav_data:
        return {
            "scheme_code": best_match["scheme_code"],
            "scheme_name": best_match["scheme_name"],
            "nav": nav_data["nav"],
            "nav_date": nav_data["date"],
        }

    return None


def recalculate_xirr(fund, current_value):
    from analyzer import parse_date

    transactions = fund.get("transactions", [])
    if not transactions:
        return None

    cash_flows = []
    today = date.today()

    for trans in transactions:
        amount = trans.get("amount", 0)
        trans_type = trans.get("type", "")
        trans_date_str = trans.get("date", "")

        try:
            trans_date = parse_date(trans_date_str)
        except:
            continue

        if trans_type in ["Purchase", "SIP", "Switch In"]:
            if amount and amount > 0:
                cash_flows.append((trans_date, -amount))
        elif trans_type in ["Redemption", "Switch Out"]:
            if amount and amount > 0:
                cash_flows.append((trans_date, amount))

    if current_value > 0:
        cash_flows.append((today, current_value))

    if len(cash_flows) >= 2:
        try:
            xirr_value = calc_xirr(cash_flows)
            if xirr_value is not None:
                return round(xirr_value * 100, 2)
        except:
            pass

    return None


def enrich_with_live_nav(analysis_data):
    for fund in analysis_data.get("funds", []):
        time.sleep(1.5)
        fund_name = fund.get("fund_name", "")

        nav_info = match_and_fetch_nav(fund_name)

        if nav_info:
            live_nav = nav_info["nav"]
            closing_units = fund.get("closing_units", 0)
            current_value = closing_units * live_nav

            fund["live_nav"] = live_nav
            fund["nav_date"] = nav_info["nav_date"]
            fund["current_value"] = round(current_value, 2)
            fund["live_nav_found"] = True

            total_invested = fund.get("total_invested", 0)
            total_redeemed = fund.get("total_redeemed", 0)

            if total_invested > 0:
                absolute_return_pct = (
                    (current_value - total_invested + total_redeemed) / total_invested
                ) * 100
                fund["absolute_return_pct"] = round(absolute_return_pct, 2)

            old_xirr = fund.get("xirr_pct")
            new_xirr = recalculate_xirr(fund, current_value)
            fund["xirr_pct"] = new_xirr if new_xirr is not None else old_xirr
        else:
            fund["live_nav_found"] = False

    total_current_value = sum(
        f.get("current_value", 0) for f in analysis_data.get("funds", [])
    )
    total_invested = analysis_data["portfolio_summary"].get("total_invested", 0)
    total_redeemed = analysis_data["portfolio_summary"].get("total_redeemed", 0)

    if total_invested > 0:
        overall_absolute_return_pct = (
            (total_current_value + total_redeemed - total_invested) / total_invested
        ) * 100
    else:
        overall_absolute_return_pct = 0

    analysis_data["portfolio_summary"]["total_current_value"] = round(
        total_current_value, 2
    )
    analysis_data["portfolio_summary"]["overall_absolute_return_pct"] = round(
        overall_absolute_return_pct, 2
    )

    return analysis_data


if __name__ == "__main__":
    import json
    from parser import parse_cams_pdf
    from analyzer import analyze_portfolio

    parsed = parse_cams_pdf(r"C:\Users\kapil\Desktop\PortfolioX\uploads\mock_cams.pdf")
    analyzed = analyze_portfolio(parsed)
    enriched = enrich_with_live_nav(analyzed)
    print(json.dumps(enriched, indent=2))
