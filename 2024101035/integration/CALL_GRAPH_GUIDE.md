# Phase 2.1 Call Graph Guide

Draw the Phase 2 call graph by hand and save the final image as:

- `2024101035/integration/diagrams/2.1_call_graph.jpeg`

## What To Draw

Each node must be a single function. Draw arrows from the caller to the callee.

Use the functions below as the main graph.

### Entry Point

- `main.main()`
- `main.print_menu()`

### System Setup

- `StreetRaceManager.__init__()`
- `RegistrationModule.__init__()`
- `CrewManagementModule.__init__()`
- `InventoryModule.__init__()`
- `AvailabilityModule.__init__()`
- `MaintenanceModule.__init__()`
- `RaceManagementModule.__init__()`
- `ResultsModule.__init__()`
- `MissionPlanningModule.__init__()`

### Registration and Crew Flow

- `StreetRaceManager.register_member() -> RegistrationModule.register_member()`
- `StreetRaceManager.assign_role() -> CrewManagementModule.assign_role()`
- `CrewManagementModule.assign_role() -> RegistrationModule.get_member()`
- `CrewManagementModule.update_skill() -> RegistrationModule.get_member()`
- `CrewManagementModule.get_members_by_role() -> RegistrationModule.all_members()`

### Inventory Flow

- `StreetRaceManager.add_car() -> InventoryModule.add_car()`
- `StreetRaceManager.stock_supplies() -> InventoryModule.add_cash()`
- `StreetRaceManager.stock_supplies() -> InventoryModule.add_spare_parts()`
- `StreetRaceManager.stock_supplies() -> InventoryModule.add_tools()`

### Race Flow

- `StreetRaceManager.create_race() -> RaceManagementModule.create_race()`
- `StreetRaceManager.enter_race() -> RaceManagementModule.enter_race()`
- `RaceManagementModule.enter_race() -> RaceManagementModule.get_race()`
- `RaceManagementModule.enter_race() -> RegistrationModule.get_member()`
- `RaceManagementModule.enter_race() -> InventoryModule.get_car()`
- `StreetRaceManager.complete_race() -> RaceManagementModule.start_race()`
- `RaceManagementModule.start_race() -> RaceManagementModule.get_race()`
- `RaceManagementModule.start_race() -> InventoryModule.get_car()`
- `StreetRaceManager.complete_race() -> AvailabilityModule.mark_busy()`
- `AvailabilityModule.mark_busy() -> RegistrationModule.get_member()`
- `StreetRaceManager.complete_race() -> RaceManagementModule.close_race()`
- `RaceManagementModule.close_race() -> RaceManagementModule.get_race()`
- `RaceManagementModule.close_race() -> InventoryModule.get_car()`
- `StreetRaceManager.complete_race() -> AvailabilityModule.mark_available()`
- `AvailabilityModule.mark_available() -> RegistrationModule.get_member()`
- `StreetRaceManager.complete_race() -> MaintenanceModule.report_damage()`
- `MaintenanceModule.report_damage() -> InventoryModule.get_car()`
- `StreetRaceManager.complete_race() -> ResultsModule.record_result()`
- `ResultsModule.record_result() -> InventoryModule.add_cash()`

### Mission Flow

- `StreetRaceManager.create_mission() -> MissionPlanningModule.create_mission()`
- `StreetRaceManager.start_mission() -> MissionPlanningModule.start_mission()`
- `MissionPlanningModule.start_mission() -> MissionPlanningModule.get_mission()`
- `MissionPlanningModule.start_mission() -> AvailabilityModule.are_roles_available()`
- `AvailabilityModule.are_roles_available() -> CrewManagementModule.get_members_by_role()`
- `CrewManagementModule.get_members_by_role() -> RegistrationModule.all_members()`
- `MissionPlanningModule.start_mission() -> AvailabilityModule.reserve_roles()`
- `AvailabilityModule.reserve_roles() -> CrewManagementModule.get_members_by_role()`
- `StreetRaceManager.complete_mission() -> MissionPlanningModule.complete_mission()`
- `MissionPlanningModule.complete_mission() -> MissionPlanningModule.get_mission()`
- `MissionPlanningModule.complete_mission() -> AvailabilityModule.release_members()`
- `AvailabilityModule.release_members() -> RegistrationModule.get_member()`
- `MissionPlanningModule.complete_mission() -> InventoryModule.add_cash()`

### Maintenance Flow

- `StreetRaceManager.repair_car() -> MaintenanceModule.repair_car()`
- `MaintenanceModule.repair_car() -> InventoryModule.get_car()`
- `MaintenanceModule.repair_car() -> AvailabilityModule.are_roles_available()`
- `MaintenanceModule.repair_car() -> AvailabilityModule.reserve_roles()`
- `MaintenanceModule.repair_car() -> InventoryModule.use_spare_parts()`
- `MaintenanceModule.repair_car() -> InventoryModule.use_tools()`
- `MaintenanceModule.repair_car() -> AvailabilityModule.release_members()`

## Drawing Tip

To keep the call graph readable, group nodes in columns by module:

- `main.py`
- `system.py`
- `registration.py` and `crew.py`
- `inventory.py`, `availability.py`, `maintenance.py`
- `race.py`, `results.py`, `missions.py`

Use arrows between columns to highlight cross-module calls clearly.
