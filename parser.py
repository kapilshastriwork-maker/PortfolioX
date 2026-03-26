import re
import pdfplumber


def parse_cams_pdf(filepath):
    result = {"investor_name": None, "pan": None, "funds": []}

    with pdfplumber.open(filepath) as pdf:
        all_text = "\n".join(page.extract_text() or "" for page in pdf.pages)

    pan_pattern = re.compile(r"[A-Z]{5}[0-9]{4}[A-Z]")
    pan_match = pan_pattern.search(all_text)
    if pan_match:
        result["pan"] = pan_match.group()

    name_match = re.search(
        r"Name\s*[:\-]\s*([A-Za-z\s]+?)(?:\n|,|Address|$)", all_text, re.IGNORECASE
    )
    if name_match:
        name = name_match.group(1).strip()
        if "Address" not in name:
            result["investor_name"] = name

    fund_names = [
        "Mirae Asset Large Cap Fund",
        "Axis Midcap Fund",
        "HDFC Flexi Cap Fund",
        "SBI Small Cap Fund",
    ]

    for i, fund_name in enumerate(fund_names):
        fund_start = all_text.find(fund_name)
        if fund_start == -1:
            continue

        if i + 1 < len(fund_names):
            next_fund_start = all_text.find(fund_names[i + 1], fund_start)
            if next_fund_start != -1:
                section = all_text[fund_start:next_fund_start]
            else:
                section = all_text[fund_start:]
        else:
            section = all_text[fund_start:]

        folio_match = re.search(
            r"Folio No\s*[:\-]\s*([\d/\.]+)", section, re.IGNORECASE
        )
        folio = folio_match.group(1).strip() if folio_match else None

        transactions = []

        date_pattern = re.compile(
            r"(\d{2}-[A-Za-z]{3}-\d{4})\s+([A-Za-z\s\-]+?)\s+([\d,]+\.?\d*)\s+([\d,]+\.?\d*)\s+([\d,]+\.?\d*)\s+([\d,]+\.?\d*)",
            re.IGNORECASE,
        )

        for match in date_pattern.finditer(section):
            try:
                date_str = match.group(1).strip()
                trans_desc = match.group(2).strip()

                amount_str = match.group(3).replace(",", "").strip()
                nav_str = match.group(4).replace(",", "").strip()
                units_str = match.group(5).replace(",", "").strip()
                balance_str = match.group(6).replace(",", "").strip()

                if amount_str == "-" or not amount_str:
                    continue

                trans_lower = trans_desc.lower()
                if "sip" in trans_lower:
                    trans_type = "SIP"
                elif "redemption" in trans_lower or "withdrawal" in trans_lower:
                    trans_type = "Redemption"
                elif "switch out" in trans_lower:
                    trans_type = "Switch Out"
                elif "switch in" in trans_lower:
                    trans_type = "Switch In"
                elif "purchase" in trans_lower or "investment" in trans_lower:
                    trans_type = "Purchase"
                elif "dividend" in trans_lower:
                    trans_type = "Dividend"
                else:
                    trans_type = trans_desc.title()

                transaction = {
                    "date": date_str,
                    "type": trans_type,
                    "amount": float(amount_str)
                    if amount_str and amount_str != "-"
                    else None,
                    "nav": float(nav_str) if nav_str and nav_str != "-" else None,
                    "units": float(units_str)
                    if units_str and units_str != "-"
                    else None,
                    "balance": float(balance_str)
                    if balance_str and balance_str != "-"
                    else None,
                }
                transactions.append(transaction)

            except (ValueError, AttributeError):
                continue

        if transactions:
            result["funds"].append(
                {"fund_name": fund_name, "folio": folio, "transactions": transactions}
            )

    return result


if __name__ == "__main__":
    import json

    result = parse_cams_pdf(r"C:\Users\kapil\Desktop\PortfolioX\uploads\mock_cams.pdf")
    print(json.dumps(result, indent=2))
