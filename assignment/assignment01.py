"""
get_yearly_revenue (연간 매출 계산)
- monthly_revenue (월간 매출)를 인수로 받고, 연간 매출(revenue for a year)을 리턴.
get_yearly_expenses (연간 비용 계산)
- monthly_expenses (월간 비용)를 인수로 받고, 연간 비용(expenses for a year)을 리턴.
get_tax_amount (세금 계산)
- profit (이익)을 인수로 받고, tax_amount (세금 금액)를 리턴.
apply_tax_credits (세액 공제 적용)
- tax_amount (세금 금액), tax_credits (세액 공제율)을 인수로 받고, 할인할 금액(amount to discount)을 리턴.

요구사항:
- get_tax_amount 함수는 if/else를 사용해야 합니다.
- 만약 profit이 100,000 초과이면, 세율은 25%가 되어야 합니다.
- 아닌 경우에는, 세율은 15%가 되어야 합니다.
"""


# 👇🏻 YOUR CODE 👇🏻:
def get_yearly_revenue(monthly_revenue):
    revenue_for_a_year = monthly_revenue * 12
    return revenue_for_a_year


def get_yearly_expenses(monthly_expenses):
    expenses_for_a_year = monthly_expenses * 12
    return expenses_for_a_year


def get_tax_amount(profit):
    if profit > 100000:
        tax_amount = 25
    else:
        tax_amount = 15
    return tax_amount


def apply_tax_credits(tax_amount, tax_credits):
    amount_to_discount = tax_amount * (tax_credits / 100)
    return amount_to_discount


# /YOUR CODE

# BLUEPRINT | DONT EDIT

monthly_revenue = 5500000
monthly_expenses = 2700000
tax_credits = 0.01

yearly_revenue = get_yearly_revenue(monthly_revenue)
yearly_expenses = get_yearly_expenses(monthly_expenses)

profit = yearly_revenue - yearly_expenses

tax_amount = get_tax_amount(profit)

final_tax_amount = tax_amount - apply_tax_credits(tax_amount, tax_credits)

print(f"Your tax bill is: ${final_tax_amount}")

# /BLUEPRINT
