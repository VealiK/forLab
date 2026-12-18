from abc import ABC, abstractmethod


class PaymentProcessor(ABC):

    @abstractmethod
    def pay(self, amount: float, currency: str) -> None: ...


class LegacyBankApi:

    def execute_transaction(self, amount_in_cents: int, iso_currency_code: str) -> bool:
        print(f"[Legacy] Списание {amount_in_cents} центов ({iso_currency_code})")
        return True


class LegacyBankAdapter(PaymentProcessor):

    def __init__(self, bank_api: LegacyBankApi):
        self._bank_api = bank_api

    def pay(self, amount: float, currency: str) -> None:
        cents = round(amount * 100)          
        up_currency = currency.upper()       

        is_success = self._bank_api.execute_transaction(cents, up_currency)
        if not is_success:
            print("Ошибка")


class CheckoutService:

    def __init__(self, processor: PaymentProcessor):
        self._processor = processor

    def checkout(self, order_total: float) -> None:
        self._processor.pay(order_total, "usd")