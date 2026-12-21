"""
Three-Factor Loan Approval Risk Tier Screener

Classifies a loan application using credit score, annual income and
debt-to-income ratio. Rules are checked in priority order:
    1. Score < 600                                      -> Rejected
    2. Score >= 750 and debt <= 40%                     -> Approved (Prime 9.0%)
    3. Score 600-749, debt <= 35%, income >= 4,00,000   -> Approved (Standard 11.5%)
    4. Anything else                                    -> Manual Review
"""

MIN_SCORE = 0
MAX_SCORE = 900
REJECT_BELOW_SCORE = 600
PRIME_MIN_SCORE = 750
PRIME_MAX_DEBT = 40
STANDARD_MAX_DEBT = 35
STANDARD_MIN_INCOME = 400000


def loan_decision(score, income, debt_ratio):
    """Return the loan decision label for the given applicant details."""
    if score < REJECT_BELOW_SCORE:
        return "Rejected"
    if score >= PRIME_MIN_SCORE and debt_ratio <= PRIME_MAX_DEBT:
        return "Approved (Prime 9.0%)"
    if (score < PRIME_MIN_SCORE
            and debt_ratio <= STANDARD_MAX_DEBT
            and income >= STANDARD_MIN_INCOME):
        return "Approved (Standard 11.5%)"
    return "Manual Review"


def main():
    try:
        score = int(input("Credit Score (0-900): "))
        income = float(input("Annual Income: Rs "))
        debt_ratio = float(input("Debt Ratio (%): ").strip().rstrip("%"))
    except ValueError:
        print("Invalid input. Please enter numeric values.")
        return

    if not MIN_SCORE <= score <= MAX_SCORE:
        print("Credit score must be between 0 and 900.")
        return
    if income < 0:
        print("Annual income cannot be negative.")
        return
    if not 0 <= debt_ratio <= 100:
        print("Debt ratio must be between 0 and 100.")
        return

    print(f"Loan Decision: {loan_decision(score, income, debt_ratio)}")


if __name__ == "__main__":
    main()
