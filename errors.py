"""Wallet errors and the checks for user input."""
class WalletError(Exception):
    """Base class for every error the wallet raises on purpose."""
    pass

class InvalidAmountError(WalletError):
    """The amount is empty, not a number or not positive."""
    pass

class UnknownCurrencyError(WalletError):
    """The currency code is not one we know."""
    pass

class RatesUnavailableError(WalletError):
    """The exchange-rate service could not be reached."""
    pass


def parse_amount(text):
    """Turn user text such as "12,5" into a positive float."""
    cleaned = text.strip().replace(',', '.')
    if cleaned == '':
        raise InvalidAmountError('amount is empty')
    try:
        amount = float(cleaned)
    except ValueError:
        raise InvalidAmountError(f'not a number: {text}')
    if amount <= 0:
        raise InvalidAmountError(f'amount must be positive, got {text}')
    return amount


def check_currency(code, known):
    """Return the code in upper case if it is in known, else raise."""
    code = code.strip().upper()
    if code not in known:
        raise UnknownCurrencyError(f'unknown currency: {code}')
    return code
