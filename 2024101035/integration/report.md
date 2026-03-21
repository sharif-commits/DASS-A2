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

https://drive.google.com/file/d/1NfqK3hpzSYwMYFRn4EzpTTxLqwlSQ0Sv/view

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

- `pytest`: `22 passed`
- application coverage: `100%`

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

### Test Case 12: Registration and crew validation rules

Scenario:

- registration is attempted with an empty name
- role assignment is attempted with an invalid role and invalid skill
- skill update is tested with both valid and invalid values

Modules involved:

- Registration
- Crew Management

Expected result:

- invalid registration and invalid role or skill values are rejected
- valid skill updates are accepted

Actual result:

- the system enforces all registration and crew-validation rules correctly

Errors found:

- none in the final implementation

### Test Case 13: Inventory validation and cash rules

Scenario:

- invalid cars, missing cars, negative cash operations, and insufficient cash deductions are tested

Modules involved:

- Inventory

Expected result:

- invalid inventory operations are rejected with validation errors
- valid cash deduction succeeds

Actual result:

- inventory validation and cash handling work correctly

Errors found:

- none in the final implementation

### Test Case 14: Inventory supply validation rules

Scenario:

- negative spare-part and tool operations are tested
- valid resource use is tested
- insufficient resource usage is tested

Modules involved:

- Inventory
- Maintenance

Expected result:

- invalid and insufficient resource operations are rejected
- valid resource use updates inventory correctly

Actual result:

- supply validation and usage rules behave correctly

Errors found:

- none in the final implementation

### Test Case 15: Race creation and lookup validation

Scenario:

- a race is created with invalid driver skill and invalid prize values
- race lookup is attempted for a missing race

Modules involved:

- Race Management

Expected result:

- invalid race definitions and missing race lookups are rejected

Actual result:

- all race-creation and lookup validation rules work correctly

Errors found:

- none in the final implementation

### Test Case 16: Race state validation before start and close

Scenario:

- a race is started before entry
- a race is closed before reaching the in-progress state

Modules involved:

- Race Management
- Inventory

Expected result:

- both invalid race-state transitions are rejected

Actual result:

- the race module enforces valid state transitions correctly

Errors found:

- none in the final implementation

### Test Case 17: Car readiness and in-use validation for race entry

Scenario:

- a damaged car is used for race entry
- an already in-use car is used for race entry

Modules involved:

- Inventory
- Race Management

Expected result:

- race entry is rejected in both cases

Actual result:

- the system blocks race entry when the car is not actually available

Errors found:

- none in the final implementation

### Test Case 18: Results validation for invalid race states

Scenario:

- result recording is attempted before race completion
- result recording is attempted without a driver

Modules involved:

- Results
- Inventory

Expected result:

- invalid results are rejected

Actual result:

- the results module validates race state and driver assignment correctly

Errors found:

- none in the final implementation

### Test Case 19: Mission creation and lookup validation

Scenario:

- a mission is created with no required roles
- a mission is created with a negative reward
- mission lookup is attempted for a missing mission

Modules involved:

- Mission Planning
- Availability
- Inventory

Expected result:

- all invalid mission definitions and missing-mission lookups are rejected

Actual result:

- mission validation and lookup rules work correctly

Errors found:

- none in the final implementation

### Test Case 20: Mission state validation

Scenario:

- a mission is completed before it starts
- a mission is started twice

Modules involved:

- Mission Planning
- Availability

Expected result:

- invalid mission-state transitions are rejected

Actual result:

- mission state handling is enforced correctly

Errors found:

- none in the final implementation

### Test Case 21: Availability rollback on failed reservation

Scenario:

- role reservation is attempted for multiple roles when only one is available

Modules involved:

- Registration
- Crew Management
- Availability

Expected result:

- reservation fails
- any partially reserved crew member is released again

Actual result:

- the system correctly rolls back partial reservation state

Errors found:

- none in the final implementation

### Test Case 22: Repair on a ready car

Scenario:

- repair is attempted on a car that is not damaged

Modules involved:

- Inventory
- Availability
- Maintenance

Expected result:

- repair is skipped and returns false

Actual result:

- the car remains ready and the repair request is safely rejected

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

The final test suite also validates module-level edge contracts that directly affect integration reliability, such as invalid race states, invalid mission states, resource shortages, and partial-reservation rollback.

## Final Verification

The final integration phase was verified with:

- `pytest`: `22 passed`
- application coverage: `100%`

## Conclusion

The StreetRace Manager integration phase now includes:

- the required six modules
- two additional modules: Availability and Maintenance
- a working command-line entry point
- integration tests for the main business interactions required by the assignment
- a hand-drawn call graph deliverable to be attached in `integration/diagrams/`
