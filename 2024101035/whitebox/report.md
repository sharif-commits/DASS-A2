# Whitebox Report

## Student Details

- Roll Number: `2024101035`
- Repository: `https://github.com/sharif-commits/DASS-A2.git`

## Overview

This report documents the white-box work completed for the MoneyPoly codebase. The work was completed in three parts:

1. drawing the control flow graph for `play_turn()`
2. improving code quality using `pylint`
3. designing white-box tests for the MoneyPoly codebase and correcting the logical issues revealed by those tests

## 1.1 Control Flow Graph

The control flow graph was prepared for the `play_turn()` function in the MoneyPoly game.

Attached CFG:

![Control Flow Graph](diagrams/1.1_CFG.jpeg)

The graph covers the main control paths in the function:

- the player is already in jail
- the player rolls triple doubles and is sent to jail
- the player rolls doubles and gets another turn
- the player completes a normal turn and the turn advances

Commit used:

- `Task 1.1: Control Flow Graph for play_turn()`

## 1.2 Code Quality Analysis

For this part, only code-quality and static-analysis issues were treated as `1.2` fixes.

Final verification result:

- `pylint` rating: `10.00/10`
- target analyzed: the full MoneyPoly code snapshot used in the whitebox submission

Important note on iterations:

- the requirement says to fix the code iteratively based on `pylint`
- it does not require one iteration per file or one commit per module
- the MoneyPoly snapshot contains multiple modules, but `pylint` warnings can be grouped and resolved by issue type across several files in the same iteration
- for that reason, the iterations below are organized by warning/fix category rather than by raw file count

### Iteration 1

Commit:

- `Iteration 1: Remove unused imports, replace bare except handling, and clean cached files`

Changes made:

- removed an unused import
- replaced a bare `except` with explicit exception handling
- removed tracked Python cache files from the assignment-facing snapshot

Why these changes belong to `1.2`:

- these are code-quality and static-analysis problems
- they improve maintainability and pylint compliance
- they do not directly change game rules

### Iteration 2

Commit:

- `Iteration 2: Fix package setup and remaining pylint findings`

Changes made:

- added package initialization for the MoneyPoly snapshot
- fixed remaining pylint-related helper issues
- cleaned small boolean and control-flow patterns that static analysis complained about

Why these changes belong to `1.2`:

- they are package/tooling fixes needed for clean static analysis
- they are not primarily driven by white-box test failures

### Iteration 3

Commit:

- `Iteration 3: Refine game module structure and remove remaining pylint issues`

Changes made:

- removed remaining unused imports from the game module
- removed unnecessary f-string usage
- simplified a few control-flow statements in the menu logic
- cleaned the module structure so pylint no longer reported remaining issues

Why this change belongs to `1.2`:

- this commit focused on code-quality cleanup and static-analysis compliance
- it was done to restore a fully clean pylint result after rebuilding the more granular history

## 1.3 White-Box Test Cases

For this part, the code changes were treated strictly as white-box-test-driven bug fixes.

Final verification result:

- `pytest`: `68 passed`

Commit used to add tests:

- `Task 1.3: Add white-box test cases for Phase 1`

Error-fix commits:

- `Error 1: Fix dice range, Go salary, and net worth calculation`
- `Error 2: Fix exact-balance purchases and rent transfer`
- `Error 3: Fix full-group ownership logic for bonus rent`
- `Error 4: Fix jail fine deduction and winner selection`

### Scope of White-Box Coverage

The final white-box suite covers the MoneyPoly codebase broadly, not only `game.py`.

Modules covered by direct tests:

- `bank.py`
- `board.py`
- `cards.py`
- `dice.py`
- `game.py`
- `player.py`
- `property.py`
- `ui.py`

What is covered:

- all major turn-flow branches in `play_turn()`
- the main decision branches in movement resolution, property handling, jail handling, auctions, trading, mortgaging, unmortgaging, and menu routing
- key variable states such as ownership, mortgage state, doubles streak, jailed/not jailed, exact balance, insufficient balance, empty deck, empty player list, and bankrupt/solvent state
- relevant edge cases such as zero amounts, negative amounts, empty collections, exact-price purchase, no bids, invalid menu selections, and unexpected player actions like trying to trade or unmortgage without ownership

Why the suite is not in the hundreds:

- many functions in this codebase are small helpers with only one or two decisions
- white-box quality depends on decision-path coverage and state coverage, not on producing an artificially large raw test count
- after expansion, the suite checks both the central game flow and the supporting modules that influence program behaviour

### Test Cases and Why They Are Needed

#### 1. Passing Go gives salary

Test:

- `test_player_move_collects_salary_when_passing_go`

Why needed:

- player movement changes both money and board position
- passing Go is a core game rule

Issue found:

- the original code only rewarded landing exactly on Go

Fix:

- updated movement logic so passing Go also gives the salary

Covered by:

- `Error 1: Fix dice range, Go salary, and net worth calculation`

#### 2. Exact-balance property purchase

Test:

- `test_buy_property_allows_exact_balance_purchase`

Why needed:

- a player with exactly enough money should still be able to buy the property

Issue found:

- the original affordability check rejected exact-balance purchases

Fix:

- changed the purchase logic to allow balance equal to price

Covered by:

- `Error 2: Fix exact-balance purchases and rent transfer`

#### 3. Monopoly rent requires full ownership

Test:

- `test_group_bonus_rent_requires_full_ownership`

Why needed:

- rent depends on internal ownership state of the whole property group

Issue found:

- the original logic could apply the bonus even without full ownership

Fix:

- corrected the group-ownership check so the bonus only applies when all group properties are owned

Covered by:

- `Error 3: Fix full-group ownership logic for bonus rent`

#### 4. Rent must transfer to owner

Test:

- `test_pay_rent_transfers_money_to_owner`

Why needed:

- rent changes the balances of two players at the same time

Issue found:

- the tenant lost money, but the owner did not receive it

Fix:

- added the owner-side balance transfer

Covered by:

- `Error 2: Fix exact-balance purchases and rent transfer`

#### 5. Jail fine must reduce balance

Test:

- `test_handle_jail_turn_paying_fine_deducts_player_balance`

Why needed:

- jail handling includes a financial branch that can easily be only half-correct

Issue found:

- the bank collected the fine, but the player's balance was not reduced

Fix:

- added balance deduction before releasing the player

Covered by:

- `Error 4: Fix jail fine deduction and winner selection`

#### 6. Winner must be highest net worth

Test:

- `test_find_winner_uses_highest_net_worth`

Why needed:

- the final game outcome depends on this choice

Issue found:

- the original winner logic selected the wrong player

Fix:

- corrected both the net-worth support logic and the winner selection

Covered by:

- `Error 1: Fix dice range, Go salary, and net worth calculation`
- `Error 4: Fix jail fine deduction and winner selection`

#### 7. Jail branch in `play_turn()`

Test:

- `test_play_turn_jail_branch_handles_turn_and_advances`

Why needed:

- this covers the branch where the player starts the turn already in jail

What it verifies:

- jail handling is called
- the turn advances afterward

#### 8. Triple-doubles branch in `play_turn()`

Test:

- `test_play_turn_triple_doubles_branch_sends_player_to_jail`

Why needed:

- this covers the special path controlled by dice state

What it verifies:

- the player is sent to jail
- normal movement does not continue
- the turn advances correctly

#### 9. Doubles branch in `play_turn()`

Test:

- `test_play_turn_doubles_branch_keeps_same_player`

Why needed:

- doubles create an extra-turn path different from the normal flow

What it verifies:

- movement happens
- the player turn does not advance

#### 10. Normal turn branch

Test:

- `test_play_turn_normal_branch_advances_turn`

Why needed:

- this is the ordinary gameplay path that should work reliably

What it verifies:

- movement happens
- the turn advances normally

#### 11. Bankruptcy cleanup

Test:

- `test_bankruptcy_releases_properties_and_removes_player`

Why needed:

- bankruptcy changes multiple parts of state at the same time

What it verifies:

- the player is eliminated
- properties become unowned
- mortgages are cleared
- the player is removed from active play

### Summary of White-Box Errors Found

The main logical issues found by the white-box tests were:

- incorrect dice range
- incorrect Go salary handling
- incorrect exact-balance purchase logic
- incorrect full-group ownership logic for rent
- missing rent transfer to the owner
- missing jail-fine deduction
- incorrect winner selection and supporting net-worth behavior

These were corrected through the `Error 1`, `Error 2`, `Error 3`, and `Error 4` commits.

### Requirement Check

The final white-box suite now satisfies the requirement in a defendable way:

- `All branches (every decision path)`: covered for the major gameplay logic and the meaningful decision points across the supporting modules in the whitebox snapshot
- `Key variable states that could affect program behavior`: covered through ownership, balance, mortgage, jail, doubles, deck, bankruptcy, and winner-selection state tests
- `Relevant edge cases`: covered through zero values, negative values, exact values, empty state, no-bid auctions, insufficient funds, and invalid user-choice paths

## Final Verification

The final white-box snapshot was verified with:

- `pytest`: `68 passed`
- `pylint`: `10.00/10`

## Conclusion

The white-box phase now includes:

- a control flow graph for `play_turn()`
- iterative pylint-driven code-quality fixes in `1.2`
- white-box test design in `1.3`
- white-box-test-driven bug fixes recorded as separate `Error #` commits

Before final submission, this file should be exported as `whitebox/report.pdf`.
