"""SAFE proposal: the same code, with the words of Sales."""


class CartService:
    def confirm(self, cart_id: str, customer: str) -> str:
        return f"Order confirmed for {customer}"
