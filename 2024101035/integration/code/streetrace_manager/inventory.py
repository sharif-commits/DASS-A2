"""Inventory module for cars, supplies, and cash."""

from streetrace_manager.models import Car


class InventoryModule:
    """Tracks the garage inventory and cash balance."""

    def __init__(self):
        self.cash_balance = 0
        self.spare_parts = 0
        self.tools = 0
        self.cars: dict[str, Car] = {}

    def add_car(self, car_id: str, model: str, top_speed: int) -> Car:
        """Add a car to inventory."""
        normalized_car_id = car_id.strip().upper()
        if not normalized_car_id:
            raise ValueError("Car ID cannot be empty.")
        if normalized_car_id in self.cars:
            raise ValueError(f"Car {normalized_car_id} already exists.")
        if top_speed <= 0:
            raise ValueError("Top speed must be positive.")

        car = Car(car_id=normalized_car_id, model=model.strip(), top_speed=top_speed)
        self.cars[normalized_car_id] = car
        return car

    def get_car(self, car_id: str) -> Car:
        """Return a car from inventory by ID."""
        normalized_car_id = car_id.strip().upper()
        try:
            return self.cars[normalized_car_id]
        except KeyError as exc:
            raise ValueError(f"Car {normalized_car_id} does not exist.") from exc

    def add_cash(self, amount: int) -> None:
        """Add cash to inventory balance."""
        if amount < 0:
            raise ValueError("Cash amount must be non-negative.")
        self.cash_balance += amount

    def deduct_cash(self, amount: int) -> None:
        """Deduct cash from inventory balance."""
        if amount < 0:
            raise ValueError("Cash amount must be non-negative.")
        if amount > self.cash_balance:
            raise ValueError("Not enough cash in inventory.")
        self.cash_balance -= amount

    def add_spare_parts(self, quantity: int) -> None:
        """Increase spare-parts inventory."""
        if quantity < 0:
            raise ValueError("Spare parts quantity must be non-negative.")
        self.spare_parts += quantity

    def add_tools(self, quantity: int) -> None:
        """Increase tool inventory."""
        if quantity < 0:
            raise ValueError("Tool quantity must be non-negative.")
        self.tools += quantity

    def use_spare_parts(self, quantity: int) -> None:
        """Consume spare parts for maintenance."""
        if quantity < 0:
            raise ValueError("Spare parts quantity must be non-negative.")
        if quantity > self.spare_parts:
            raise ValueError("Not enough spare parts available.")
        self.spare_parts -= quantity

    def use_tools(self, quantity: int) -> None:
        """Consume tool availability for maintenance."""
        if quantity < 0:
            raise ValueError("Tool quantity must be non-negative.")
        if quantity > self.tools:
            raise ValueError("Not enough tools available.")
        self.tools -= quantity
