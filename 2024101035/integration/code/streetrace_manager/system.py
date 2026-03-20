"""System orchestrator for StreetRace Manager."""

from streetrace_manager.availability import AvailabilityModule
from streetrace_manager.crew import CrewManagementModule
from streetrace_manager.inventory import InventoryModule
from streetrace_manager.maintenance import MaintenanceModule
from streetrace_manager.missions import MissionPlanningModule
from streetrace_manager.race import RaceManagementModule
from streetrace_manager.registration import RegistrationModule
from streetrace_manager.results import ResultsModule


class StreetRaceManager:
    """High-level facade that integrates all StreetRace modules."""

    def __init__(self):
        self.registration = RegistrationModule()
        self.crew_management = CrewManagementModule(self.registration)
        self.inventory = InventoryModule()
        self.availability = AvailabilityModule(
            self.registration, self.crew_management
        )
        self.maintenance = MaintenanceModule(self.inventory, self.availability)
        self.race_management = RaceManagementModule(
            self.registration, self.crew_management, self.inventory
        )
        self.results = ResultsModule(self.inventory)
        self.mission_planning = MissionPlanningModule(
            self.availability, self.inventory
        )

    def register_member(self, name: str) -> int:
        """Register a crew member and return the assigned member ID."""
        return self.registration.register_member(name).member_id

    def assign_role(self, member_id: int, role: str, skill_level: int) -> None:
        """Assign a crew role and skill level."""
        self.crew_management.assign_role(member_id, role, skill_level)

    def add_car(self, car_id: str, model: str, top_speed: int) -> None:
        """Add a race car to inventory."""
        self.inventory.add_car(car_id, model, top_speed)

    def stock_supplies(self, cash: int = 0, spare_parts: int = 0, tools: int = 0) -> None:
        """Stock the inventory with cash, spare parts, and tools."""
        self.inventory.add_cash(cash)
        self.inventory.add_spare_parts(spare_parts)
        self.inventory.add_tools(tools)

    def create_race(self, name: str, required_driver_skill: int, prize_money: int) -> int:
        """Create a race and return its ID."""
        return self.race_management.create_race(
            name, required_driver_skill, prize_money
        ).race_id

    def enter_race(self, race_id: int, driver_id: int, car_id: str) -> None:
        """Assign a driver and car to a race."""
        self.race_management.enter_race(race_id, driver_id, car_id)

    def complete_race(
        self, race_id: int, finishing_position: int, damaged: bool = False
    ):
        """Run the closing flow for a race and record its result."""
        race = self.race_management.start_race(race_id)
        self.availability.mark_busy(race.driver_id or 0)
        try:
            closed_race = self.race_management.close_race(
                race_id, finishing_position, damaged
            )
        finally:
            self.availability.mark_available(race.driver_id or 0)

        if damaged and closed_race.car_id is not None:
            self.maintenance.report_damage(closed_race.car_id)
        return self.results.record_result(closed_race)

    def create_mission(self, name: str, required_roles: list[str], reward: int = 0) -> int:
        """Create a mission and return its ID."""
        return self.mission_planning.create_mission(
            name, required_roles, reward
        ).mission_id

    def start_mission(self, mission_id: int):
        """Start a mission after role validation."""
        return self.mission_planning.start_mission(mission_id)

    def complete_mission(self, mission_id: int):
        """Complete a mission and release the assigned crew."""
        return self.mission_planning.complete_mission(mission_id)

    def repair_car(self, car_id: str) -> bool:
        """Repair a damaged car if the required mechanic and supplies exist."""
        return self.maintenance.repair_car(car_id)
