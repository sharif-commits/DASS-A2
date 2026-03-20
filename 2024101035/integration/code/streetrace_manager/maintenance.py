"""Vehicle maintenance module."""

from streetrace_manager.availability import AvailabilityModule
from streetrace_manager.inventory import InventoryModule


class MaintenanceModule:
    """Handles damage reporting and repairs for race cars."""

    def __init__(self, inventory: InventoryModule, availability: AvailabilityModule):
        self.inventory = inventory
        self.availability = availability

    def report_damage(self, car_id: str) -> None:
        """Mark a car as damaged after a race or mission."""
        car = self.inventory.get_car(car_id)
        car.status = "damaged"

    def repair_car(self, car_id: str) -> bool:
        """Repair a damaged car if mechanics, parts, and tools are available."""
        car = self.inventory.get_car(car_id)
        if car.status != "damaged":
            return False
        if not self.availability.are_roles_available(["mechanic"]):
            return False
        if self.inventory.spare_parts < 1 or self.inventory.tools < 1:
            return False

        mechanic_ids = self.availability.reserve_roles(["mechanic"])
        try:
            self.inventory.use_spare_parts(1)
            self.inventory.use_tools(1)
            car.status = "ready"
            return True
        finally:
            self.availability.release_members(mechanic_ids)
