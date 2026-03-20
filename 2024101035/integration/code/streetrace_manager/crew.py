"""Crew management module."""

from streetrace_manager.registration import RegistrationModule


VALID_ROLES = {"driver", "mechanic", "strategist", "scout", "medic"}


class CrewManagementModule:
    """Assigns roles and tracks crew skill levels."""

    def __init__(self, registration: RegistrationModule):
        self.registration = registration

    def assign_role(self, member_id: int, role: str, skill_level: int) -> None:
        """Assign a validated role and skill level to a registered member."""
        member = self.registration.get_member(member_id)
        normalized_role = role.strip().lower()
        if normalized_role not in VALID_ROLES:
            raise ValueError(f"Invalid crew role: {role}")
        if skill_level < 1 or skill_level > 10:
            raise ValueError("Skill level must be between 1 and 10.")

        member.role = normalized_role
        member.skill_level = skill_level

    def update_skill(self, member_id: int, skill_level: int) -> None:
        """Update the skill level for a registered member."""
        member = self.registration.get_member(member_id)
        if skill_level < 1 or skill_level > 10:
            raise ValueError("Skill level must be between 1 and 10.")
        member.skill_level = skill_level

    def get_members_by_role(self, role: str) -> list:
        """Return all members currently assigned to the given role."""
        normalized_role = role.strip().lower()
        return [
            member
            for member in self.registration.all_members()
            if member.role == normalized_role
        ]
