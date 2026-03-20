"""Mission planning module."""

from streetrace_manager.availability import AvailabilityModule
from streetrace_manager.inventory import InventoryModule
from streetrace_manager.models import Mission


class MissionPlanningModule:
    """Plans and executes crew missions with role validation."""

    def __init__(self, availability: AvailabilityModule, inventory: InventoryModule):
        self.availability = availability
        self.inventory = inventory
        self._missions: dict[int, Mission] = {}
        self._next_mission_id = 1

    def create_mission(
        self, name: str, required_roles: list[str], reward: int = 0
    ) -> Mission:
        """Create a mission with required crew roles."""
        if not required_roles:
            raise ValueError("Mission must require at least one role.")
        if reward < 0:
            raise ValueError("Mission reward cannot be negative.")

        mission = Mission(
            mission_id=self._next_mission_id,
            name=name.strip(),
            required_roles=[role.strip().lower() for role in required_roles],
            reward=reward,
        )
        self._missions[mission.mission_id] = mission
        self._next_mission_id += 1
        return mission

    def get_mission(self, mission_id: int) -> Mission:
        """Return a mission by ID."""
        try:
            return self._missions[mission_id]
        except KeyError as exc:
            raise ValueError(f"Mission {mission_id} does not exist.") from exc

    def start_mission(self, mission_id: int) -> Mission:
        """Start a mission only if required roles are available."""
        mission = self.get_mission(mission_id)
        if mission.status != "planned":
            raise ValueError("Mission must be in planned state before it starts.")
        if not self.availability.are_roles_available(mission.required_roles):
            raise ValueError("Mission cannot start because required roles are unavailable.")

        mission.assigned_member_ids = self.availability.reserve_roles(
            mission.required_roles
        )
        mission.status = "in_progress"
        return mission

    def complete_mission(self, mission_id: int) -> Mission:
        """Complete a mission, release crew, and credit reward money."""
        mission = self.get_mission(mission_id)
        if mission.status != "in_progress":
            raise ValueError("Mission must be in progress before completion.")

        self.availability.release_members(mission.assigned_member_ids)
        mission.status = "completed"
        self.inventory.add_cash(mission.reward)
        return mission
