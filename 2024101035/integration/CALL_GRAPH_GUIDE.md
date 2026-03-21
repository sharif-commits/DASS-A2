# Phase 2.1 Call Graph Guide

Draw the Phase 2 call graph by hand and save the final image as:

- `2024101035/integration/diagrams/2.1_call_graph.jpeg`

## What a Call Graph Shows

A call graph shows which function calls which other function.

- each node is one function
- each arrow goes from caller to callee
- modules should be visually separated

Do not draw classes or files as nodes. Draw functions only.

## Best Drawing Layout

Draw the graph in five vertical columns from left to right:

1. `main.py`
2. `system.py`
3. `registration.py` and `crew.py`
4. `inventory.py`, `availability.py`, and `maintenance.py`
5. `race.py`, `results.py`, and `missions.py`

Write the module names at the top of each column.

## What To Put In Each Column

### Column 1: `main.py`

Draw these function boxes:

- `main()`
- `print_menu()`

### Column 2: `system.py`

Draw these function boxes:

- `StreetRaceManager.__init__()`
- `register_member()`
- `assign_role()`
- `add_car()`
- `stock_supplies()`
- `create_race()`
- `enter_race()`
- `complete_race()`
- `create_mission()`
- `start_mission()`
- `complete_mission()`
- `repair_car()`

### Column 3: `registration.py` and `crew.py`

Draw these function boxes:

- `RegistrationModule.__init__()`
- `register_member()`
- `get_member()`
- `all_members()`
- `CrewManagementModule.__init__()`
- `assign_role()`
- `update_skill()`
- `get_members_by_role()`

### Column 4: `inventory.py`, `availability.py`, and `maintenance.py`

Draw these function boxes:

- `InventoryModule.__init__()`
- `add_car()`
- `get_car()`
- `add_cash()`
- `add_spare_parts()`
- `add_tools()`
- `use_spare_parts()`
- `use_tools()`
- `AvailabilityModule.__init__()`
- `mark_busy()`
- `mark_available()`
- `are_roles_available()`
- `reserve_roles()`
- `release_members()`
- `MaintenanceModule.__init__()`
- `report_damage()`
- `repair_car()`

### Column 5: `race.py`, `results.py`, and `missions.py`

Draw these function boxes:

- `RaceManagementModule.__init__()`
- `create_race()`
- `get_race()`
- `enter_race()`
- `start_race()`
- `close_race()`
- `ResultsModule.__init__()`
- `record_result()`
- `MissionPlanningModule.__init__()`
- `create_mission()`
- `get_mission()`
- `start_mission()`
- `complete_mission()`

## Arrows Within The Same Column

These are arrows between functions that are placed in the same column.

### Inside Column 1

- `main()` -> `print_menu()`

### Inside Column 3

- `assign_role()` -> `get_member()`
- `update_skill()` -> `get_member()`
- `get_members_by_role()` -> `all_members()`

### Inside Column 4

- `reserve_roles()` -> `release_members()`
- `report_damage()` -> `get_car()`
- `repair_car()` -> `get_car()`
- `repair_car()` -> `are_roles_available()`
- `repair_car()` -> `reserve_roles()`
- `repair_car()` -> `use_spare_parts()`
- `repair_car()` -> `use_tools()`
- `repair_car()` -> `release_members()`

### Inside Column 5

- `enter_race()` -> `get_race()`
- `start_race()` -> `get_race()`
- `close_race()` -> `get_race()`
- `start_mission()` -> `get_mission()`
- `complete_mission()` -> `get_mission()`

## Arrows Across Columns

These are arrows from one column to another column.

### From Column 1 to Column 2

- `main()` -> `StreetRaceManager.__init__()`
- `main()` -> `StreetRaceManager.register_member()`
- `main()` -> `StreetRaceManager.assign_role()`
- `main()` -> `StreetRaceManager.add_car()`
- `main()` -> `StreetRaceManager.stock_supplies()`
- `main()` -> `StreetRaceManager.create_race()`
- `main()` -> `StreetRaceManager.enter_race()`
- `main()` -> `StreetRaceManager.complete_race()`
- `main()` -> `StreetRaceManager.create_mission()`
- `main()` -> `StreetRaceManager.start_mission()`
- `main()` -> `StreetRaceManager.complete_mission()`
- `main()` -> `StreetRaceManager.repair_car()`

### From Column 2 to Columns 3, 4, and 5

- `StreetRaceManager.__init__()` -> `RegistrationModule.__init__()`
- `StreetRaceManager.__init__()` -> `CrewManagementModule.__init__()`
- `StreetRaceManager.__init__()` -> `InventoryModule.__init__()`
- `StreetRaceManager.__init__()` -> `AvailabilityModule.__init__()`
- `StreetRaceManager.__init__()` -> `MaintenanceModule.__init__()`
- `StreetRaceManager.__init__()` -> `RaceManagementModule.__init__()`
- `StreetRaceManager.__init__()` -> `ResultsModule.__init__()`
- `StreetRaceManager.__init__()` -> `MissionPlanningModule.__init__()`
- `register_member()` -> `RegistrationModule.register_member()`
- `assign_role()` -> `CrewManagementModule.assign_role()`
- `add_car()` -> `InventoryModule.add_car()`
- `stock_supplies()` -> `InventoryModule.add_cash()`
- `stock_supplies()` -> `InventoryModule.add_spare_parts()`
- `stock_supplies()` -> `InventoryModule.add_tools()`
- `create_race()` -> `RaceManagementModule.create_race()`
- `enter_race()` -> `RaceManagementModule.enter_race()`
- `create_mission()` -> `MissionPlanningModule.create_mission()`
- `start_mission()` -> `MissionPlanningModule.start_mission()`
- `complete_mission()` -> `MissionPlanningModule.complete_mission()`
- `repair_car()` -> `MaintenanceModule.repair_car()`

### Extra Race-Completion Arrows From Column 2

- `complete_race()` -> `RaceManagementModule.start_race()`
- `complete_race()` -> `AvailabilityModule.mark_busy()`
- `complete_race()` -> `RaceManagementModule.close_race()`
- `complete_race()` -> `AvailabilityModule.mark_available()`
- `complete_race()` -> `MaintenanceModule.report_damage()`
- `complete_race()` -> `ResultsModule.record_result()`

### From Column 5 to Columns 3 and 4

- `enter_race()` -> `RegistrationModule.get_member()`
- `enter_race()` -> `InventoryModule.get_car()`
- `start_race()` -> `InventoryModule.get_car()`
- `close_race()` -> `InventoryModule.get_car()`
- `record_result()` -> `InventoryModule.add_cash()`
- `start_mission()` -> `AvailabilityModule.are_roles_available()`
- `start_mission()` -> `AvailabilityModule.reserve_roles()`
- `complete_mission()` -> `AvailabilityModule.release_members()`
- `complete_mission()` -> `InventoryModule.add_cash()`

### From Column 4 to Column 3

- `mark_busy()` -> `RegistrationModule.get_member()`
- `mark_available()` -> `RegistrationModule.get_member()`
- `are_roles_available()` -> `CrewManagementModule.get_members_by_role()`
- `reserve_roles()` -> `CrewManagementModule.get_members_by_role()`
- `release_members()` -> `RegistrationModule.get_member()`

## How To Draw Neatly

- use rectangles for each function
- keep arrows mostly left to right
- use one color for arrows within the same column
- use another color for arrows across columns
- leave enough horizontal space so arrows do not overlap too much
- if the page gets crowded, put race flow in the upper half and mission plus maintenance flow in the lower half

## Final Check Before Taking Photo

Make sure:

- every node is a function
- every arrow represents a real direct call
- `main()` points to the `StreetRaceManager` functions
- `complete_race()` points to race, availability, maintenance, and results
- `start_mission()` and `complete_mission()` connect to availability and inventory
- `repair_car()` connects to both availability and inventory

## Final Step

After drawing:

1. take a clear photo
2. crop it neatly
3. save it as `2024101035/integration/diagrams/2.1_call_graph.jpeg`
