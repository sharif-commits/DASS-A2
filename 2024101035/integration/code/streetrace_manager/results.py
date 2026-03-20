"""Results module."""

from streetrace_manager.inventory import InventoryModule
from streetrace_manager.models import Race


class ResultsModule:
    """Records race outcomes, prize money, and rankings."""

    def __init__(self, inventory: InventoryModule):
        self.inventory = inventory
        self.rankings: dict[int, int] = {}

    def record_result(self, race: Race) -> Race:
        """Store a completed race result and award prize money if earned."""
        if race.status != "completed":
            raise ValueError("Race must be completed before results are recorded.")
        if race.driver_id is None:
            raise ValueError("Completed race has no driver.")

        self.rankings[race.driver_id] = race.finishing_position or 0
        if race.finishing_position == 1:
            self.inventory.add_cash(race.prize_money)
            race.prize_awarded = race.prize_money
        elif race.finishing_position == 2:
            half_prize = race.prize_money // 2
            self.inventory.add_cash(half_prize)
            race.prize_awarded = half_prize
        else:
            race.prize_awarded = 0
        return race
