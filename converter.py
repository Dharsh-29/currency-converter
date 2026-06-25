"""
Currency Converter (Fixed Rates)
--------------------------------
A simple CLI tool to convert an amount from one currency to another
using a fixed exchange rate table (no internet/API required).
"""

# Fixed exchange rates relative to 1 USD.
# Example: 1 USD = 0.90 EUR
EXCHANGE_RATES = {
    "USD": 1.0,
    "EUR": 0.90,
    "GBP": 0.78,
    "INR": 83.50,
    "JPY": 144.30,
}


def convert(amount: float, from_currency: str, to_currency: str) -> float:
    """
    Convert `amount` from `from_currency` to `to_currency` using fixed rates.

    Logic:
    1. Convert the source amount into USD first (our "base" currency).
    2. Convert that USD amount into the target currency.

    This two-step approach means we only need rates relative to USD,
    instead of storing a rate for every possible currency pair.
    """
    from_currency = from_currency.upper()
    to_currency = to_currency.upper()

    if from_currency not in EXCHANGE_RATES:
        raise ValueError(f"Unsupported currency: {from_currency}")
    if to_currency not in EXCHANGE_RATES:
        raise ValueError(f"Unsupported currency: {to_currency}")
    if amount < 0:
        raise ValueError("Amount cannot be negative")

    amount_in_usd = amount / EXCHANGE_RATES[from_currency]
    converted_amount = amount_in_usd * EXCHANGE_RATES[to_currency]

    return round(converted_amount, 2)


def run_cli():
    """Handles user input/output. Kept separate from convert() so that
    convert() can be tested without needing to simulate terminal input."""
    print("=== Currency Converter ===")
    print(f"Supported currencies: {', '.join(EXCHANGE_RATES.keys())}")

    try:
        amount = float(input("Enter amount: "))
        from_currency = input("From currency (e.g. USD): ")
        to_currency = input("To currency (e.g. EUR): ")

        result = convert(amount, from_currency, to_currency)
        print(f"{amount} {from_currency.upper()} = {result} {to_currency.upper()}")

    except ValueError as e:
        print(f"Error: {e}")


if __name__ == "__main__":
    run_cli()