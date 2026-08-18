def withdraw_money(amount):
    if amount > 1000:
        raise ValueError("Amount too large!")
    print("Withdrawing", amount)

# This is fine:
withdraw_money(500)

# This will crash intentionally:
# withdraw_money(2000)
# Uncomment the line above to see the custom error!
