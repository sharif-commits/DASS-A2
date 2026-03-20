# Integration Report

## Student Details

- Roll Number: `2024101035`
- Repository: `https://github.com/sharif-commits/DASS-A2.git`

## Overview

This report presents the Phase 2 integration testing work completed for the StreetRace Manager system. The system was designed as a command-line application with the following required modules:

- Registration
- Crew Management
- Inventory
- Race Management
- Results
- Mission Planning

Two additional modules were also implemented:

- Availability
- Maintenance

The extra modules were added to support realistic coordination between races, missions, crew availability, and damaged vehicles.

## 2.1 Call Graph

The call graph was prepared for the final StreetRace Manager implementation.

Attached call graph:

![Call Graph](diagrams/2.1_call_graph.jpeg)

The graph shows:

- calls within modules
- calls between modules
- the high-level control flow through the `StreetRaceManager` system facade
- the interactions between racing, missions, maintenance, inventory, and crew handling

## System Design Summary

### Required Modules

#### Registration Module

- registers crew members in the system
- stores the member identity before operational role assignment

#### Crew Management Module

- assigns roles such as driver, mechanic, strategist, scout, and medic
- tracks skill levels for crew members

#### Inventory Module

- stores cars, spare parts, tools, and the cash balance
- supports prize-money updates and maintenance resource usage

#### Race Management Module

- creates races
- validates driver and car selection
- ensures only suitable drivers and ready cars can enter a race

#### Results Module

- records completed race outcomes
- updates driver rankings
- transfers prize money to inventory

#### Mission Planning Module

- creates missions with required crew roles
- starts missions only when the required roles are available
- releases crew and awards rewards on completion

### Additional Modules

#### Availability Module

- tracks whether crew members are available or already assigned
- supports role validation for races, missions, and repairs

#### Maintenance Module

- marks cars as damaged after races
- repairs damaged cars only when a mechanic and required inventory resources are available

## 2.2 Integration Test Design

The integration test suite was written using `pytest` and focused on how modules work together, not only on isolated functions.

Final verification:

- `pytest`: `11 passed`
- application coverage: `88%`

### Test Case 1: Register a driver and enter a race

Scenario:

- a crew member is registered
- the driver role is assigned
- a car is added
- the driver is entered into a race

Modules involved:

- Registration
- Crew Management
- Inventory
- Race Management

Expected result:

- the driver is accepted into the race
- the assigned car is linked to the race

Actual result:

- the race stores the correct driver, car, and ready state

Errors found:

- none in the final implementation

### Test Case 2: Attempt to enter a race without a registered driver

Scenario:

- a race exists
- a non-existent driver ID is used for race entry

Modules involved:

- Registration
- Inventory
- Race Management

Expected result:

- race entry is rejected

Actual result:

- the system raises a validation error for an unregistered crew member

Errors found:

- none in the final implementation

### Test Case 3: Attempt to enter a race with a non-driver role

Scenario:

- a mechanic is registered
- the mechanic is entered into a race

Modules involved:

- Registration
- Crew Management
- Inventory
- Race Management

Expected result:

- race entry is rejected because only drivers may race

Actual result:

- the system rejects the race entry correctly

Errors found:

- none in the final implementation

### Test Case 4: Complete a race and update prize money and rankings

Scenario:

- a race is created and entered
- the race is completed in first place

Modules involved:

- Registration
- Crew Management
- Inventory
- Race Management
- Results
- Availability

Expected result:

- the race result is stored
- prize money is added to inventory
- the driver ranking is updated

Actual result:

- cash balance, ranking, and final race status all update correctly

Errors found:

- none in the final implementation

### Test Case 5: Complete a race in second place

Scenario:

- a race is completed in second place

Modules involved:

- Inventory
- Race Management
- Results

Expected result:

- partial prize money is awarded

Actual result:

- half the prize money is credited correctly

Errors found:

- none in the final implementation

### Test Case 6: Prevent a mission when required roles are unavailable

Scenario:

- a mission requires both driver and mechanic
- the mechanic is already unavailable

Modules involved:

- Registration
- Crew Management
- Availability
- Mission Planning

Expected result:

- the mission should not start

Actual result:

- the mission is blocked with a role-availability error

Errors found:

- none in the final implementation

### Test Case 7: Start and complete a mission with valid roles

Scenario:

- a mission is created with the required roles available
- the mission is started and completed

Modules involved:

- Registration
- Crew Management
- Availability
- Mission Planning
- Inventory

Expected result:

- the mission starts successfully
- assigned crew become unavailable during the mission
- reward money is added to inventory on completion

Actual result:

- all role reservations and reward updates occur correctly

Errors found:

- none in the final implementation

### Test Case 8: Prevent role assignment before registration

Scenario:

- a role is assigned to a member ID that does not exist

Modules involved:

- Registration
- Crew Management

Expected result:

- the role assignment is rejected

Actual result:

- the system raises a registration validation error

Errors found:

- none in the final implementation

### Test Case 9: Damaged race car requires mechanic availability for repair

Scenario:

- a race finishes with damage
- a mechanic is occupied in a mission
- repair is attempted before and after that mission

Modules involved:

- Registration
- Crew Management
- Inventory
- Race Management
- Results
- Mission Planning
- Availability
- Maintenance

Expected result:

- repair fails while the mechanic is busy
- repair succeeds once the mechanic becomes available again

Actual result:

- the damaged car is blocked from repair during the mission and repaired successfully after crew release

Errors found:

- none in the final implementation

### Test Case 10: Repair fails without required supplies

Scenario:

- a mechanic exists
- a damaged car exists
- spare parts and tools are missing

Modules involved:

- Crew Management
- Inventory
- Availability
- Maintenance

Expected result:

- repair should fail because the system lacks required resources

Actual result:

- repair is correctly rejected and the car remains damaged

Errors found:

- none in the final implementation

### Test Case 11: Driver skill must satisfy race requirements

Scenario:

- a driver with insufficient skill tries to enter a race

Modules involved:

- Registration
- Crew Management
- Inventory
- Race Management

Expected result:

- the driver cannot enter the race

Actual result:

- the race entry is correctly rejected

Errors found:

- none in the final implementation

## Why These Tests Are Needed

These tests were chosen because they validate the important integration paths shown in the call graph:

- identity must flow from registration into crew management
- role assignment affects who may race and which missions may start
- race completion must interact with inventory and results
- mission planning must depend on real-time crew availability
- car damage from races must affect maintenance and mechanic availability

In simple terms, the tests prove that the modules behave correctly when combined into one working system.

## Final Verification

The final integration phase was verified with:

- `pytest`: `11 passed`
- application coverage: `88%`

## Conclusion

The StreetRace Manager integration phase now includes:

- the required six modules
- two additional modules: Availability and Maintenance
- a working command-line entry point
- integration tests for the main business interactions required by the assignment
- a hand-drawn call graph deliverable to be attached in `integration/diagrams/`
