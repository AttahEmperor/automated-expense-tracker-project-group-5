import re

class ExpenseManager:
    pass
class ExpenseManager:

    def extract_amount(self, text):
        matches = re.findall(r'[\d,]+\.?\d*', text)

        amounts = []
        for m in matches:
            clean = m.replace(",", "")
            try:
                amounts.append(float(clean))
            except:
                continue

        return max(amounts) if amounts else 0.0

    def categorize(self, text):
        text = text.lower()

        if any(w in text for w in ["uber","bolt"]):
            return "Transport"
        elif any(w in text for w in ["shoprite","spar","supermarket"]):
            return "Groceries"
        elif any(w in text for w in ["kfc","restaurant","food"]):
            return "Food"
        elif any(w in text for w in ["opay","transfer","bank"]):
            return "Transfer"
        elif any(w in text for w in ["netflix","spotify"]):
            return "Entertainment"
        else:
            return "Other"

    def extract_vendor(self, text):
        lines = [l.strip() for l in text.split("\n") if l.strip()]
        for line in lines[:5]:
            if len(line) > 3 and not any(c.isdigit() for c in line):
                return line
        return "Unknown"

    def extract_date(self, text):
        patterns = [
            r'\d{2}/\d{2}/\d{4}',
            r'\d{2}-\d{2}-\d{4}'
        ]
        for p in patterns:
            match = re.search(p, text)
            if match:
                return match.group()
        return "Unknown"