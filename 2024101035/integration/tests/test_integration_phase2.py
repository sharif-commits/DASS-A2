"""Integration tests for StreetRace Manager."""

import pytest

from streetrace_manager import StreetRaceManager


@pytest.fixture
def manager():
    """Create a fresh StreetRace Manager system for each test."""
    return StreetRaceManager()


def test_register_driver_then_enter_race_succeeds(manager):
    driver_id = manager.register_member("Rhea")
    manager.assign_role(driver_id, "driver", 8)
    manager.add_car("rx7", "Mazda RX-7", 240)
    race_id = manager.create_race("Dock Sprint", required_driver_skill=6, prize_money=5000)

    manager.enter_race(race_id, driver_id, "rx7")

    race = manager.race_management.get_race(race_id)
    assert race.driver_id == driver_id
    assert race.car_id == "RX7"
    assert race.status == "ready"


def test_race_entry_without_registered_driver_is_rejected(manager):
    manager.add_car("supra", "Toyota Supra", 250)
    race_id = manager.create_race("Night Run", required_driver_skill=5, prize_money=4000)

    with pytest.raises(ValueError, match="not registered"):
        manager.enter_race(race_id, 999, "supra")


def test_only_driver_role_can_enter_a_race(manager):
    mechanic_id = manager.register_member("Kabir")
    manager.assign_role(mechanic_id, "mechanic", 7)
    manager.add_car("gtr", "Nissan GTR", 260)
    race_id = manager.create_race("Tunnel Dash", required_driver_skill=5, prize_money=3000)

    with pytest.raises(ValueError, match="driver role"):
        manager.enter_race(race_id, mechanic_id, "gtr")


def test_completing_race_updates_results_rankings_and_inventory_cash(manager):
    driver_id = manager.register_member("Asha")
    manager.assign_role(driver_id, "driver", 9)
    manager.add_car("evo", "Lancer Evo", 245)
    race_id = manager.create_race("Harbor Loop", required_driver_skill=7, prize_money=6000)
    manager.enter_race(race_id, driver_id, "evo")

    result = manager.complete_race(race_id, finishing_position=1, damaged=False)

    assert result.status == "completed"
    assert result.prize_awarded == 6000
    assert manager.inventory.cash_balance == 6000
    assert manager.results.rankings[driver_id] == 1


def test_second_place_awards_half_prize(manager):
    driver_id = manager.register_member("Ishaan")
    manager.assign_role(driver_id, "driver", 8)
    manager.add_car("m3", "BMW M3", 235)
    race_id = manager.create_race("Bridge Clash", required_driver_skill=6, prize_money=5000)
    manager.enter_race(race_id, driver_id, "m3")

    result = manager.complete_race(race_id, finishing_position=2, damaged=False)

    assert result.prize_awarded == 2500
    assert manager.inventory.cash_balance == 2500


def test_mission_cannot_start_if_required_roles_are_unavailable(manager):
    driver_id = manager.register_member("Neel")
    mechanic_id = manager.register_member("Mira")
    manager.assign_role(driver_id, "driver", 8)
    manager.assign_role(mechanic_id, "mechanic", 7)
    mission_id = manager.create_mission("Supply Rescue", ["driver", "mechanic"], reward=1500)

    manager.availability.mark_busy(mechanic_id)

    with pytest.raises(ValueError, match="required roles are unavailable"):
        manager.start_mission(mission_id)


def test_mission_start_and_completion_validate_roles_and_reward_inventory(manager):
    driver_id = manager.register_member("Farah")
    strategist_id = manager.register_member("Dev")
    manager.assign_role(driver_id, "driver", 7)
    manager.assign_role(strategist_id, "strategist", 6)
    mission_id = manager.create_mission("Escort Run", ["driver", "strategist"], reward=2200)

    mission = manager.start_mission(mission_id)
    assert mission.status == "in_progress"
    assert manager.registration.get_member(driver_id).available is False
    assert manager.registration.get_member(strategist_id).available is False

    mission = manager.complete_mission(mission_id)
    assert mission.status == "completed"
    assert manager.inventory.cash_balance == 2200
    assert manager.registration.get_member(driver_id).available is True
    assert manager.registration.get_member(strategist_id).available is True


def test_role_cannot_be_assigned_before_registration(manager):
    with pytest.raises(ValueError, match="not registered"):
        manager.assign_role(100, "driver", 5)


def test_damaged_race_car_requires_available_mechanic_for_repair(manager):
    driver_id = manager.register_member("Sana")
    mechanic_id = manager.register_member("Raghu")
    manager.assign_role(driver_id, "driver", 8)
    manager.assign_role(mechanic_id, "mechanic", 8)
    manager.add_car("nsx", "Honda NSX", 255)
    manager.stock_supplies(spare_parts=3, tools=2)
    race_id = manager.create_race("Old City Sprint", required_driver_skill=6, prize_money=4500)
    manager.enter_race(race_id, driver_id, "nsx")

    manager.complete_race(race_id, finishing_position=3, damaged=True)
    assert manager.inventory.get_car("nsx").status == "damaged"

    mechanic_mission_id = manager.create_mission("Field Extraction", ["mechanic"], reward=500)
    manager.start_mission(mechanic_mission_id)
    assert manager.repair_car("nsx") is False

    manager.complete_mission(mechanic_mission_id)
    assert manager.repair_car("nsx") is True
    assert manager.inventory.get_car("nsx").status == "ready"


def test_repair_fails_when_supplies_are_missing_even_if_mechanic_exists(manager):
    mechanic_id = manager.register_member("Tara")
    manager.assign_role(mechanic_id, "mechanic", 9)
    manager.add_car("r8", "Audi R8", 250)
    manager.maintenance.report_damage("r8")

    assert manager.repair_car("r8") is False
    assert manager.inventory.get_car("r8").status == "damaged"


def test_driver_skill_must_meet_race_requirement(manager):
    driver_id = manager.register_member("Veer")
    manager.assign_role(driver_id, "driver", 4)
    manager.add_car("sti", "Subaru STI", 230)
    race_id = manager.create_race("Canyon Rush", required_driver_skill=7, prize_money=3000)

    with pytest.raises(ValueError, match="skill level is too low"):
        manager.enter_race(race_id, driver_id, "sti")
