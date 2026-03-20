"""Command-line entry point for StreetRace Manager."""

from streetrace_manager import StreetRaceManager


def print_menu() -> None:
    """Print the available CLI commands."""
    print("\nStreetRace Manager")
    print("1. Register crew member")
    print("2. Assign crew role")
    print("3. Add car to inventory")
    print("4. Stock inventory")
    print("5. Create race")
    print("6. Enter race")
    print("7. Complete race")
    print("8. Create mission")
    print("9. Start mission")
    print("10. Complete mission")
    print("11. Repair car")
    print("0. Exit")


def main() -> None:
    """Run a simple interactive CLI for manual system checks."""
    manager = StreetRaceManager()

    while True:
        print_menu()
        choice = input("Choose an option: ").strip()

        try:
            if choice == "0":
                print("Exiting StreetRace Manager.")
                break
            if choice == "1":
                name = input("Crew member name: ")
                member_id = manager.register_member(name)
                print(f"Registered crew member with ID {member_id}.")
            elif choice == "2":
                member_id = int(input("Member ID: "))
                role = input("Role: ")
                skill = int(input("Skill level (1-10): "))
                manager.assign_role(member_id, role, skill)
                print("Role assigned successfully.")
            elif choice == "3":
                car_id = input("Car ID: ")
                model = input("Model: ")
                top_speed = int(input("Top speed: "))
                manager.add_car(car_id, model, top_speed)
                print("Car added successfully.")
            elif choice == "4":
                cash = int(input("Cash to add: "))
                parts = int(input("Spare parts to add: "))
                tools = int(input("Tools to add: "))
                manager.stock_supplies(cash=cash, spare_parts=parts, tools=tools)
                print("Inventory updated successfully.")
            elif choice == "5":
                name = input("Race name: ")
                required_skill = int(input("Required driver skill: "))
                prize_money = int(input("Prize money: "))
                race_id = manager.create_race(name, required_skill, prize_money)
                print(f"Race created with ID {race_id}.")
            elif choice == "6":
                race_id = int(input("Race ID: "))
                driver_id = int(input("Driver ID: "))
                car_id = input("Car ID: ")
                manager.enter_race(race_id, driver_id, car_id)
                print("Race entry completed.")
            elif choice == "7":
                race_id = int(input("Race ID: "))
                position = int(input("Finishing position: "))
                damaged = input("Was the car damaged? (y/n): ").strip().lower() == "y"
                race = manager.complete_race(race_id, position, damaged=damaged)
                print(
                    f"Race completed. Prize awarded: ${race.prize_awarded}. "
                    f"Damage reported: {race.damage_reported}."
                )
            elif choice == "8":
                name = input("Mission name: ")
                roles = input("Required roles (comma-separated): ").split(",")
                reward = int(input("Reward: "))
                mission_id = manager.create_mission(name, roles, reward)
                print(f"Mission created with ID {mission_id}.")
            elif choice == "9":
                mission_id = int(input("Mission ID: "))
                manager.start_mission(mission_id)
                print("Mission started.")
            elif choice == "10":
                mission_id = int(input("Mission ID: "))
                manager.complete_mission(mission_id)
                print("Mission completed.")
            elif choice == "11":
                car_id = input("Car ID: ")
                repaired = manager.repair_car(car_id)
                print("Car repaired." if repaired else "Car could not be repaired.")
            else:
                print("Invalid choice.")
        except ValueError as exc:
            print(f"Error: {exc}")


if __name__ == "__main__":
    main()
