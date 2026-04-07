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