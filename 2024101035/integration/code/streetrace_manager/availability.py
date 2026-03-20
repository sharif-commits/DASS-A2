"""Availability module for reserving crew members by role."""

from streetrace_manager.crew import CrewManagementModule
from streetrace_manager.registration import RegistrationModule


class AvailabilityModule:
    """Tracks which crew members are available for races and missions."""

    def __init__(
        self, registration: RegistrationModule, crew_management: CrewManagementModule
    ):
        self.registration = registration
        self.crew_management = crew_management

    def mark_busy(self, member_id: int) -> None:
        """Mark a crew member as unavailable."""
        member = self.registration.get_member(member_id)
        member.available = False

    def mark_available(self, member_id: int) -> None:
        """Mark a crew member as available again."""
        member = self.registration.get_member(member_id)
        member.available = True

    def are_roles_available(self, required_roles: list[str]) -> bool:
        """Return True if every required role has an available crew member."""
        chosen_ids: set[int] = set()
        for role in required_roles:
            candidates = [
                member
                for member in self.crew_management.get_members_by_role(role)
                if member.available and member.member_id not in chosen_ids
            ]
            if not candidates:
                return False
            chosen_ids.add(candidates[0].member_id)
        return True

    def reserve_roles(self, required_roles: list[str]) -> list[int]:
        """Reserve one available member per required role and return their IDs."""
        reserved_ids = []
        for role in required_roles:
            candidates = [
                member
                for member in self.crew_management.get_members_by_role(role)
                if member.available and member.member_id not in reserved_ids
            ]
            if not candidates:
                self.release_members(reserved_ids)
                raise ValueError(f"Required role unavailable: {role}")
            chosen = candidates[0]
            chosen.available = False
            reserved_ids.append(chosen.member_id)
        return reserved_ids

    def release_members(self, member_ids: list[int]) -> None:
        """Release previously reserved crew members."""
        for member_id in member_ids:
            self.registration.get_member(member_id).available = True
