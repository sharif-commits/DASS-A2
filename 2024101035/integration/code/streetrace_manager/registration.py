"""Registration module for new crew members."""

from streetrace_manager.models import CrewMember


class RegistrationModule:
    """Registers crew members before they receive operational roles."""

    def __init__(self):
        self._members: dict[int, CrewMember] = {}
        self._next_member_id = 1

    def register_member(self, name: str) -> CrewMember:
        """Register a crew member with an initial unassigned role."""
        cleaned_name = name.strip()
        if not cleaned_name:
            raise ValueError("Crew member name cannot be empty.")

        member = CrewMember(member_id=self._next_member_id, name=cleaned_name)
        self._members[member.member_id] = member
        self._next_member_id += 1
        return member

    def get_member(self, member_id: int) -> CrewMember:
        """Return a registered crew member by ID."""
        try:
            return self._members[member_id]
        except KeyError as exc:
            raise ValueError(f"Crew member {member_id} is not registered.") from exc

    def all_members(self) -> list[CrewMember]:
        """Return all registered crew members."""
        return list(self._members.values())
