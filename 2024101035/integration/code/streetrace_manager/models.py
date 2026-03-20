"""Domain models used by StreetRace Manager."""

from dataclasses import dataclass, field


@dataclass
class CrewMember:
    member_id: int
    name: str
    role: str = "unassigned"
    skill_level: int = 0
    available: bool = True


@dataclass
class Car:
    car_id: str
    model: str
    top_speed: int
    status: str = "ready"
    in_use: bool = False


@dataclass
class Race:
    race_id: int
    name: str
    required_driver_skill: int
    prize_money: int
    driver_id: int | None = None
    car_id: str | None = None
    status: str = "created"
    finishing_position: int | None = None
    damage_reported: bool = False
    prize_awarded: int = 0


@dataclass
class Mission:
    mission_id: int
    name: str
    required_roles: list[str]
    reward: int = 0
    assigned_member_ids: list[int] = field(default_factory=list)
    status: str = "planned"
