"""Extended integration and module-contract tests for StreetRace Manager."""

import pytest

from streetrace_manager import StreetRaceManager
from streetrace_manager.models import Race


@pytest.fixture
def manager():
    """Create a fresh StreetRace Manager system for each test."""
    return StreetRaceManager()


def test_registration_and_crew_validation_rules(manager):
    with pytest.raises(ValueError, match="cannot be empty"):
        manager.register_member("   ")

    member_id = manager.register_member("Aarav")

    with pytest.raises(ValueError, match="Invalid crew role"):
        manager.assign_role(member_id, "hacker", 5)

    with pytest.raises(ValueError, match="between 1 and 10"):
        manager.assign_role(member_id, "driver", 11)

    manager.assign_role(member_id, "driver", 4)
    manager.crew_management.update_skill(member_id, 7)
    assert manager.registration.get_member(member_id).skill_level == 7

    with pytest.raises(ValueError, match="between 1 and 10"):
        manager.crew_management.update_skill(member_id, 0)


def test_inventory_validation_and_cash_contracts(manager):
    with pytest.raises(ValueError, match="cannot be empty"):
        manager.add_car("   ", "Ghost", 200)

    with pytest.raises(ValueError, match="Top speed must be positive"):
        manager.add_car("ghost", "Ghost", 0)

    manager.add_car("ghost", "Ghost", 200)

    with pytest.raises(ValueError, match="already exists"):
        manager.add_car("ghost", "Ghost", 200)

    with pytest.raises(ValueError, match="does not exist"):
        manager.inventory.get_car("missing")

    with pytest.raises(ValueError, match="non-negative"):
        manager.inventory.add_cash(-1)

    manager.inventory.add_cash(500)
    manager.inventory.deduct_cash(200)
    assert manager.inventory.cash_balance == 300

    with pytest.raises(ValueError, match="non-negative"):
        manager.inventory.deduct_cash(-1)

    with pytest.raises(ValueError, match="Not enough cash"):
        manager.inventory.deduct_cash(999)


def test_inventory_supply_validation_rules(manager):
    with pytest.raises(ValueError, match="non-negative"):
        manager.inventory.add_spare_parts(-1)

    with pytest.raises(ValueError, match="non-negative"):
        manager.inventory.add_tools(-1)

    manager.inventory.add_spare_parts(1)
    manager.inventory.add_tools(1)
    manager.inventory.use_spare_parts(1)
    manager.inventory.use_tools(1)
    assert manager.inventory.spare_parts == 0
    assert manager.inventory.tools == 0

    with pytest.raises(ValueError, match="non-negative"):
        manager.inventory.use_spare_parts(-1)

    with pytest.raises(ValueError, match="Not enough spare parts"):
        manager.inventory.use_spare_parts(1)

    with pytest.raises(ValueError, match="non-negative"):
        manager.inventory.use_tools(-1)

    with pytest.raises(ValueError, match="Not enough tools"):
        manager.inventory.use_tools(1)


def test_race_creation_and_lookup_validation(manager):
    with pytest.raises(ValueError, match="between 1 and 10"):
        manager.create_race("Bad Race", 11, 100)

    with pytest.raises(ValueError, match="cannot be negative"):
        manager.create_race("Bad Race", 5, -10)

    with pytest.raises(ValueError, match="does not exist"):
        manager.race_management.get_race(999)


def test_race_cannot_start_or_close_in_invalid_state(manager):
    race_id = manager.create_race("No Entry Race", 5, 1000)

    with pytest.raises(ValueError, match="without an assigned driver and car"):
        manager.race_management.start_race(race_id)

    with pytest.raises(ValueError, match="must be in progress"):
        manager.race_management.close_race(race_id, 1, False)


def test_car_must_be_ready_and_not_in_use_for_race_entry(manager):
    driver_id = manager.register_member("Rudra")
    manager.assign_role(driver_id, "driver", 8)
    manager.add_car("s15", "Silvia", 225)
    race_id = manager.create_race("Expressway", 5, 2000)

    car = manager.inventory.get_car("s15")
    car.status = "damaged"
    with pytest.raises(ValueError, match="not ready for the race"):
        manager.enter_race(race_id, driver_id, "s15")

    car.status = "ready"
    car.in_use = True
    with pytest.raises(ValueError, match="not ready for the race"):
        manager.enter_race(race_id, driver_id, "s15")


def test_results_reject_invalid_race_states(manager):
    race = Race(
        race_id=1,
        name="Invalid Result",
        required_driver_skill=5,
        prize_money=1000,
        driver_id=1,
        status="created",
    )
    with pytest.raises(ValueError, match="must be completed"):
        manager.results.record_result(race)

    race.status = "completed"
    race.driver_id = None
    with pytest.raises(ValueError, match="has no driver"):
        manager.results.record_result(race)


def test_mission_creation_and_lookup_validation(manager):
    with pytest.raises(ValueError, match="at least one role"):
        manager.create_mission("Empty Mission", [], reward=10)

    with pytest.raises(ValueError, match="cannot be negative"):
        manager.create_mission("Negative Reward", ["driver"], reward=-1)

    with pytest.raises(ValueError, match="does not exist"):
        manager.mission_planning.get_mission(999)


def test_mission_cannot_start_twice_or_complete_before_start(manager):
    driver_id = manager.register_member("Zara")
    manager.assign_role(driver_id, "driver", 7)
    mission_id = manager.create_mission("Courier", ["driver"], reward=200)

    with pytest.raises(ValueError, match="in progress before completion"):
        manager.complete_mission(mission_id)

    manager.start_mission(mission_id)
    with pytest.raises(ValueError, match="planned state before it starts"):
        manager.start_mission(mission_id)


def test_availability_reserve_roles_rolls_back_on_failure(manager):
    driver_id = manager.register_member("Nikhil")
    manager.assign_role(driver_id, "driver", 6)

    with pytest.raises(ValueError, match="Required role unavailable"):
        manager.availability.reserve_roles(["driver", "mechanic"])

    assert manager.registration.get_member(driver_id).available is True


def test_repair_car_returns_false_when_vehicle_is_not_damaged(manager):
    mechanic_id = manager.register_member("Mason")
    manager.assign_role(mechanic_id, "mechanic", 8)
    manager.add_car("z4", "BMW Z4", 220)
    manager.stock_supplies(spare_parts=2, tools=2)

    assert manager.repair_car("z4") is False
    assert manager.inventory.get_car("z4").status == "ready"
