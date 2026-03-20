# Whitebox Report

## Student Details

- Roll Number: `2024101035`
- Repository: `https://github.com/sharif-commits/DASS-A2.git`

## Overview

This report presents the Phase 1 white-box testing work completed for the MoneyPoly system. The work is organized into three required parts:

1. Control Flow Graph
2. Code Quality Analysis
3. White-Box Test Cases

## 1.1 Control Flow Graph

The control flow graph was prepared for the `play_turn()` function, which is the central turn-management routine in MoneyPoly.

Attached CFG:

https://drive.google.com/file/d/18R3Lvg4vzlhyYcCcLO2JSnjCqk0KigX1/view

The graph captures the main execution paths of the function:

- the current player starts the turn in jail
- the player rolls three doubles in a row and is sent to jail
- the player rolls doubles and receives another turn
- the player completes a normal turn and the turn advances

Commit:

- `Task 1.1: Control Flow Graph for play_turn()`

## 1.2 Code Quality Analysis

The MoneyPoly code snapshot included in the whitebox submission was analyzed using `pylint`. The warnings were resolved iteratively, and each round of improvements was saved in a separate commit.

Final result:

- `pylint`: `10.00/10`

### Iteration 1

Commit:

- `Iteration 1: Remove unused imports, replace bare except handling, and clean cached files`

Changes completed:

- removed unused imports
- replaced bare exception handling with explicit exception handling
- removed tracked cache artifacts from the submission snapshot

### Iteration 2

Commit:

- `Iteration 2: Fix package setup and remaining pylint findings`

Changes completed:

- corrected package setup needed for clean analysis and imports
- fixed remaining helper-level pylint findings
- cleaned boolean and control-flow patterns reported by static analysis

### Iteration 3

Commit:

- `Iteration 3: Refine game module structure and remove remaining pylint issues`

Changes completed:

- removed remaining unused imports from the game module
- removed unnecessary f-string usage
- simplified control-flow patterns reported by pylint

The iterations were organized by warning category and code-quality work completed in each round. This satisfies the requirement to fix the code iteratively based on `pylint`.

## 1.3 White-Box Test Cases

White-box test cases were designed for the MoneyPoly codebase with emphasis on internal decision paths, important state changes, and edge cases. The final suite checks the main gameplay logic as well as the supporting modules that affect program behaviour.

Final result:

- `pytest`: `68 passed`
- application coverage: `97%`

### Modules Covered

The final white-box suite directly tests:

- `bank.py`
- `board.py`
- `cards.py`
- `dice.py`
- `game.py`
- `player.py`
- `property.py`
- `ui.py`

### Coverage Summary

Application coverage measured on the submitted MoneyPoly snapshot:

- `bank.py`: `100%`
- `board.py`: `97%`
- `cards.py`: `100%`
- `config.py`: `100%`
- `dice.py`: `96%`
- `game.py`: `98%`
- `player.py`: `98%`
- `property.py`: `95%`
- `ui.py`: `91%`
- overall application coverage: `97%`

### Commits for 1.3

Test addition commits:

- `Task 1.3: Add white-box test cases for Phase 1`
- `Task 1.3: Expand white-box branch and state coverage across MoneyPoly modules`

Error-fix commits:

- `Error 1: Fix dice range, Go salary, and net worth calculation`
- `Error 2: Fix exact-balance purchases and rent transfer`
- `Error 3: Fix full-group ownership logic for bonus rent`
- `Error 4: Fix jail fine deduction and winner selection`

### Test Design Coverage

The final suite covers:

- all major decision paths in `play_turn()`
- movement resolution branches such as `go_to_jail`, tax tiles, free parking, chance, community chest, property tiles, and blank tiles
- property-handling branches for buy, auction, skip, self-owned property, and rent payment
- jail-handling branches for using a card, paying a fine, and forced release
- trading, mortgaging, unmortgaging, auction, bankruptcy, and winner-selection branches
- helper-module behavior in bank, board, cards, dice, player, property, and UI support functions

### Key Variable States Covered

The tests cover important internal states that directly affect behaviour, including:

- owned and unowned properties
- mortgaged and unmortgaged properties
- exact-balance and insufficient-balance player states
- jailed and non-jailed states
- doubles streak values
- empty and non-empty decks
- solvent and bankrupt players
- empty and non-empty player lists

### Edge Cases Covered

The final suite includes edge cases such as:

- zero and negative values
- exact-price property purchases
- no-bid auctions
- invalid menu selections
- invalid trade and unmortgage attempts
- empty collections and empty player states
- unexpected actions such as trying to trade without ownership

### Representative Test Cases

#### 1. Passing Go gives salary

Test:

- `test_player_move_collects_salary_when_passing_go`

Purpose:

- verifies that player movement updates both board position and salary correctly when passing Go

Result:

- passing Go correctly awards salary

#### 2. Exact-balance property purchase

Test:

- `test_buy_property_allows_exact_balance_purchase`

Purpose:

- verifies that a player with balance equal to the property price can still complete the purchase

Result:

- exact-balance purchase works correctly

#### 3. Monopoly bonus rent

Test:

- `test_group_bonus_rent_requires_full_ownership`

Purpose:

- verifies that bonus rent is applied only when the owner controls the full property group

Result:

- bonus rent is applied only for complete group ownership

#### 4. Rent transfer

Test:

- `test_pay_rent_transfers_money_to_owner`

Purpose:

- verifies that rent deducts money from the tenant and transfers it to the property owner

Result:

- rent transfer updates both player balances correctly

#### 5. Jail fine deduction

Test:

- `test_handle_jail_turn_paying_fine_deducts_player_balance`

Purpose:

- verifies that paying to leave jail correctly reduces the player balance and releases the player

Result:

- the fine is deducted correctly and jail state is updated correctly

#### 6. Winner selection

Test:

- `test_find_winner_uses_highest_net_worth`

Purpose:

- verifies that the final winner is chosen using the highest net worth

Result:

- winner selection now uses the correct net-worth rule

#### 7. Branch coverage in `play_turn()`

Tests:

- `test_play_turn_jail_branch_handles_turn_and_advances`
- `test_play_turn_triple_doubles_branch_sends_player_to_jail`
- `test_play_turn_doubles_branch_keeps_same_player`
- `test_play_turn_normal_branch_advances_turn`

Purpose:

- verifies the main branch structure of the central turn-handling function

Result:

- the important turn-flow branches execute correctly

#### 8. Bankruptcy handling

Test:

- `test_bankruptcy_releases_properties_and_removes_player`

Purpose:

- verifies that bankruptcy updates multiple connected states correctly

Result:

- the player is eliminated, ownership is cleared, mortgages are reset, and the player is removed from the game

### Errors Corrected

The white-box tests helped identify and confirm the correction of the following logical issues:

- dice range logic
- passing-Go salary logic
- exact-balance property purchase logic
- rent transfer to the owner
- full-group ownership logic for bonus rent
- jail fine deduction logic
- winner-selection logic based on net worth

These corrections were recorded in the `Error 1` to `Error 4` commits listed above.

## Final Verification

The final whitebox submission was verified with:

- `pytest`: `68 passed`
- `pylint`: `10.00/10`
- application coverage: `97%`

## Conclusion

Phase 1 white-box work for MoneyPoly now includes:

- a control flow graph for `play_turn()`
- iterative `pylint`-based code-quality improvement
- a broad white-box test suite across the submitted MoneyPoly snapshot
- separate error-fix commits for the logical issues identified through white-box testing
