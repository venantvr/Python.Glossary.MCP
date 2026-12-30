"""BREAKING proposal: three words that Sales has banned."""


class BasketService:
    def confirm(self, basket_id: str, buyer: str) -> str:
        return f"Purchase confirmed for {buyer}"
