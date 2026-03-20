"""Race management module."""

from streetrace_manager.crew import CrewManagementModule
from streetrace_manager.inventory import InventoryModule
from streetrace_manager.models import Race
from streetrace_manager.registration import RegistrationModule


class RaceManagementModule:
    """Creates races and validates driver/car selections."""

    def __init__(
        self,
        registration: RegistrationModule,
        crew_management: CrewManagementModule,
        inventory: InventoryModule,
    ):
        self.registration = registration
        self.crew_management = crew_management
        self.inventory = inventory
        self._races: dict[int, Race] = {}
        self._next_race_id = 1

    def create_race(
        self, name: str, required_driver_skill: int, prize_money: int
    ) -> Race:
        """Create and store a race definition."""
        if required_driver_skill < 1 or required_driver_skill > 10:
            raise ValueError("Required driver skill must be between 1 and 10.")
        if prize_money < 0:
            raise ValueError("Prize money cannot be negative.")

        race = Race(
            race_id=self._next_race_id,
            name=name.strip(),
            required_driver_skill=required_driver_skill,
            prize_money=prize_money,
        )
        self._races[race.race_id] = race
        self._next_race_id += 1
        return race

    def get_race(self, race_id: int) -> Race:
        """Return a race by ID."""
        try:
            return self._races[race_id]
        except KeyError as exc:
            raise ValueError(f"Race {race_id} does not exist.") from exc

    def enter_race(self, race_id: int, driver_id: int, car_id: str) -> Race:
        """Enter a registered driver and available car into a race."""
        race = self.get_race(race_id)
        driver = self.registration.get_member(driver_id)
        car = self.inventory.get_car(car_id)

        if driver.role != "driver":
            raise ValueError("Only crew members with the driver role may race.")
        if driver.skill_level < race.required_driver_skill:
            raise ValueError("Driver skill level is too low for this race.")
        if car.status != "ready" or car.in_use:
            raise ValueError("Car is not ready for the race.")

        race.driver_id = driver_id
        race.car_id = car.car_id
        race.status = "ready"
        return race

    def start_race(self, race_id: int) -> Race:
        """Start a race after validating that driver and car are assigned."""
        race = self.get_race(race_id)
        if race.driver_id is None or race.car_id is None:
            raise ValueError("Race cannot start without an assigned driver and car.")

        car = self.inventory.get_car(race.car_id)
        car.in_use = True
        race.status = "in_progress"
        return race

    def close_race(self, race_id: int, finishing_position: int, damaged: bool) -> Race:
        """Close a race and free the assigned car."""
        race = self.get_race(race_id)
        if race.status != "in_progress":
            raise ValueError("Race must be in progress before it can be closed.")

        car = self.inventory.get_car(race.car_id or "")
        car.in_use = False
        race.status = "completed"
        race.finishing_position = finishing_position
        race.damage_reported = damaged
        return race
