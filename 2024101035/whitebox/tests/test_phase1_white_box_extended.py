from moneypoly.bank import Bank
from moneypoly.board import Board
from moneypoly.cards import CardDeck
from moneypoly.dice import Dice
from moneypoly.game import Game
from moneypoly.player import Player
from moneypoly.property import Property, PropertyGroup
from moneypoly import ui


def test_bank_pay_out_returns_zero_for_non_positive_amount():
    bank = Bank()

    assert bank.pay_out(0) == 0
    assert bank.pay_out(-5) == 0


def test_bank_pay_out_raises_when_funds_are_insufficient():
    bank = Bank()

    try:
        bank.pay_out(bank.get_balance() + 1)
        assert False, "Expected ValueError for insufficient bank funds"
    except ValueError:
        assert True


def test_bank_give_loan_ignores_non_positive_amount():
    bank = Bank()
    player = Player("A")
    start_balance = player.balance

    bank.give_loan(player, 0)

    assert player.balance == start_balance
    assert bank.loan_count() == 0


def test_bank_give_loan_tracks_positive_loan():
    bank = Bank()
    player = Player("A")
    start_balance = player.balance

    bank.give_loan(player, 120)

    assert player.balance == start_balance + 120
    assert bank.loan_count() == 1
    assert bank.total_loans_issued() == 120


def test_card_deck_draw_returns_none_when_empty():
    deck = CardDeck([])

    assert deck.draw() is None
    assert deck.peek() is None


def test_card_deck_cycles_through_cards():
    deck = CardDeck([{"value": 1}, {"value": 2}])

    assert deck.draw()["value"] == 1
    assert deck.draw()["value"] == 2
    assert deck.draw()["value"] == 1


def test_card_deck_peek_does_not_advance_index():
    deck = CardDeck([{"value": 1}, {"value": 2}])

    assert deck.peek()["value"] == 1
    assert deck.draw()["value"] == 1


def test_board_tile_types_cover_special_property_and_blank():
    board = Board()

    assert board.get_tile_type(0) == "go"
    assert board.get_tile_type(1) == "property"
    assert board.get_tile_type(12) == "blank"


def test_board_is_purchasable_handles_unowned_owned_and_mortgaged():
    board = Board()
    prop = board.get_property_at(1)
    owner = Player("Owner")

    assert board.is_purchasable(1) is True
    prop.owner = owner
    assert board.is_purchasable(1) is False
    prop.owner = None
    prop.is_mortgaged = True
    assert board.is_purchasable(1) is False


def test_board_owned_and_unowned_queries_reflect_state():
    board = Board()
    owner = Player("Owner")
    prop = board.get_property_at(1)
    prop.owner = owner
    owner.add_property(prop)

    assert prop in board.properties_owned_by(owner)
    assert prop not in board.unowned_properties()


def test_property_mortgage_and_unmortgage_cover_both_states():
    prop = Property("Test", 1, 100, 10)

    assert prop.mortgage() == 50
    assert prop.mortgage() == 0
    assert prop.unmortgage() == 55
    assert prop.unmortgage() == 0


def test_property_is_available_depends_on_owner_and_mortgage():
    prop = Property("Test", 1, 100, 10)
    owner = Player("Owner")

    assert prop.is_available() is True
    prop.owner = owner
    assert prop.is_available() is False
    prop.owner = None
    prop.is_mortgaged = True
    assert prop.is_available() is False


def test_property_group_all_owned_by_false_when_player_is_none():
    group = PropertyGroup("Brown", "brown")

    assert group.all_owned_by(None) is False


def test_safe_int_input_returns_default_on_invalid_input(monkeypatch):
    monkeypatch.setattr("builtins.input", lambda _: "abc")

    assert ui.safe_int_input(">", default=9) == 9


def test_confirm_returns_true_only_for_y(monkeypatch):
    monkeypatch.setattr("builtins.input", lambda _: "y")
    assert ui.confirm(">") is True

    monkeypatch.setattr("builtins.input", lambda _: "n")
    assert ui.confirm(">") is False


def test_buy_property_fails_when_player_cannot_afford():
    game = Game(["A", "B"])
    player = game.players[0]
    prop = game.board.get_property_at(39)
    player.balance = prop.price - 1

    assert game.buy_property(player, prop) is False
    assert prop.owner is None


def test_pay_rent_does_nothing_for_mortgaged_property():
    game = Game(["Tenant", "Owner"])
    tenant, owner = game.players
    prop = game.board.get_property_at(1)
    prop.owner = owner
    prop.is_mortgaged = True
    owner.add_property(prop)
    tenant_start = tenant.balance
    owner_start = owner.balance

    game.pay_rent(tenant, prop)

    assert tenant.balance == tenant_start
    assert owner.balance == owner_start


def test_mortgage_property_success_and_repeat_failure():
    game = Game(["A", "B"])
    player = game.players[0]
    prop = game.board.get_property_at(1)
    prop.owner = player
    player.add_property(prop)

    assert game.mortgage_property(player, prop) is True
    assert game.mortgage_property(player, prop) is False


def test_unmortgage_property_handles_wrong_owner_and_insufficient_balance():
    game = Game(["A", "B"])
    owner, other = game.players
    prop = game.board.get_property_at(1)
    prop.owner = owner
    owner.add_property(prop)
    prop.is_mortgaged = True
    other.balance = 0

    assert game.unmortgage_property(other, prop) is False
    owner.balance = 0
    assert game.unmortgage_property(owner, prop) is False


def test_trade_covers_invalid_owner_invalid_balance_and_success():
    game = Game(["Seller", "Buyer"])
    seller, buyer = game.players
    prop = game.board.get_property_at(1)

    assert game.trade(seller, buyer, prop, 100) is False
    prop.owner = seller
    seller.add_property(prop)
    buyer.balance = 10
    assert game.trade(seller, buyer, prop, 100) is False
    buyer.balance = 500
    seller_start = seller.balance
    buyer_start = buyer.balance
    assert game.trade(seller, buyer, prop, 100) is True
    assert prop.owner == buyer
    assert seller.balance == seller_start + 100
    assert buyer.balance == buyer_start - 100


def test_auction_property_handles_no_bids(monkeypatch):
    game = Game(["A", "B"])
    prop = game.board.get_property_at(1)
    bids = iter([0, 0])
    monkeypatch.setattr("moneypoly.ui.safe_int_input", lambda prompt, default=0: next(bids))

    game.auction_property(prop)

    assert prop.owner is None


def test_auction_property_awards_to_highest_valid_bidder(monkeypatch):
    game = Game(["A", "B"])
    prop = game.board.get_property_at(1)
    a, b = game.players
    bids = iter([50, 80])
    monkeypatch.setattr("moneypoly.ui.safe_int_input", lambda prompt, default=0: next(bids))

    game.auction_property(prop)

    assert prop.owner == b
    assert prop in b.properties


def test_handle_jail_turn_uses_card_when_available(monkeypatch):
    game = Game(["A", "B"])
    player = game.players[0]
    player.in_jail = True
    player.get_out_of_jail_cards = 1
    responses = iter([True])
    monkeypatch.setattr("moneypoly.ui.confirm", lambda prompt: next(responses))
    monkeypatch.setattr(game.dice, "roll", lambda: 5)
    monkeypatch.setattr(game.dice, "describe", lambda: "2 + 3 = 5")
    moves = []
    monkeypatch.setattr(game, "_move_and_resolve", lambda current, steps: moves.append((current, steps)))

    game._handle_jail_turn(player)

    assert player.in_jail is False
    assert player.get_out_of_jail_cards == 0
    assert moves == [(player, 5)]


def test_handle_jail_turn_forces_release_after_third_turn(monkeypatch):
    game = Game(["A", "B"])
    player = game.players[0]
    player.in_jail = True
    player.jail_turns = 2
    start_balance = player.balance
    responses = iter([False, False])
    monkeypatch.setattr("moneypoly.ui.confirm", lambda prompt: next(responses))
    monkeypatch.setattr(game.dice, "roll", lambda: 4)
    monkeypatch.setattr(game.dice, "describe", lambda: "2 + 2 = 4")
    moves = []
    monkeypatch.setattr(game, "_move_and_resolve", lambda current, steps: moves.append((current, steps)))

    game._handle_jail_turn(player)

    assert player.in_jail is False
    assert player.jail_turns == 0
    assert player.balance == start_balance - 50
    assert moves == [(player, 4)]


def test_apply_card_collect_and_pay_change_balances():
    game = Game(["A", "B"])
    player = game.players[0]
    start_balance = player.balance

    game._apply_card(player, {"description": "Collect", "action": "collect", "value": 50})
    assert player.balance == start_balance + 50

    game._apply_card(player, {"description": "Pay", "action": "pay", "value": 20})
    assert player.balance == start_balance + 30


def test_apply_card_none_is_a_no_op():
    game = Game(["A", "B"])
    player = game.players[0]
    start_balance = player.balance
    start_position = player.position

    game._apply_card(player, None)

    assert player.balance == start_balance
    assert player.position == start_position


def test_apply_card_jail_and_jail_free_cover_state_changes():
    game = Game(["A", "B"])
    player = game.players[0]

    game._apply_card(player, {"description": "Jail", "action": "jail", "value": 0})
    assert player.in_jail is True

    player.in_jail = False
    game._apply_card(player, {"description": "Free", "action": "jail_free", "value": 0})
    assert player.get_out_of_jail_cards == 1


def test_apply_card_move_to_passes_go_and_handles_property(monkeypatch):
    game = Game(["A", "B"])
    player = game.players[0]
    player.position = 39
    handled = []
    monkeypatch.setattr(game, "_handle_property_tile", lambda current, prop: handled.append((current, prop.position)))

    game._apply_card(player, {"description": "Move", "action": "move_to", "value": 1})

    assert player.position == 1
    assert handled == [(player, 1)]


def test_apply_card_birthday_and_collect_from_all_transfer_when_affordable():
    game = Game(["A", "B", "C"])
    player = game.players[0]
    other1 = game.players[1]
    other2 = game.players[2]
    other2.balance = 5
    start_balance = player.balance

    game._apply_card(player, {"description": "Birthday", "action": "birthday", "value": 10})
    assert player.balance == start_balance + 10

    start_balance = player.balance
    game._apply_card(player, {"description": "Collect all", "action": "collect_from_all", "value": 10})
    assert player.balance == start_balance + 10
    assert other1.balance == 1480


def test_find_winner_returns_none_when_no_players():
    game = Game(["A", "B"])
    game.players.clear()

    assert game.find_winner() is None


def test_bank_summary_and_repr_emit_expected_text(capsys):
    bank = Bank()

    bank.summary()
    output = capsys.readouterr().out

    assert "Bank reserves" in output
    assert "Loans issued" in output
    assert "Bank(" in repr(bank)


def test_dice_roll_tracks_doubles_and_non_doubles(monkeypatch):
    values = iter([3, 3, 2, 5])
    monkeypatch.setattr("random.randint", lambda a, b: next(values))
    dice = Dice()

    first_total = dice.roll()
    second_total = dice.roll()

    assert first_total == 6
    assert dice.doubles_streak == 0
    assert second_total == 7
    assert dice.is_doubles() is False


def test_dice_reset_and_describe_cover_both_formats():
    dice = Dice()
    dice.die1 = 4
    dice.die2 = 4
    dice.doubles_streak = 2

    assert "DOUBLES" in dice.describe()
    dice.reset()
    assert dice.total() == 0
    assert dice.doubles_streak == 0


def test_player_money_validation_and_jail_status_line():
    player = Player("A")

    try:
        player.add_money(-1)
        assert False, "Expected ValueError for negative add_money"
    except ValueError:
        assert True

    try:
        player.deduct_money(-1)
        assert False, "Expected ValueError for negative deduct_money"
    except ValueError:
        assert True

    player.go_to_jail()
    assert player.in_jail is True
    assert "[JAILED]" in player.status_line()


def test_player_property_helpers_cover_add_remove_and_bankruptcy_state():
    player = Player("A")
    prop = Property("Test", 1, 100, 10)

    player.add_property(prop)
    player.add_property(prop)
    assert player.count_properties() == 1
    player.remove_property(prop)
    assert player.count_properties() == 0
    player.remove_property(prop)
    player.balance = 1
    assert player.is_bankrupt() is False
    player.balance = 0
    assert player.is_bankrupt() is True


def test_property_group_helpers_cover_add_counts_size_and_bonus_rent():
    group = PropertyGroup("Brown", "brown")
    owner = Player("Owner")
    first = Property("A", 1, 60, 2)
    second = Property("B", 3, 60, 4)

    group.add_property(first)
    group.add_property(second)
    first.owner = owner
    second.owner = owner

    assert first.get_rent() == 4
    assert group.get_owner_counts()[owner] == 2
    assert group.size() == 2


def test_property_get_rent_returns_zero_when_mortgaged():
    prop = Property("Test", 1, 100, 10)
    prop.is_mortgaged = True

    assert prop.get_rent() == 0


def test_card_deck_helpers_cover_remaining_count_len_and_repr(monkeypatch):
    deck = CardDeck([{"value": 1}, {"value": 2}, {"value": 3}])

    assert len(deck) == 3
    assert deck.cards_remaining() == 3
    deck.draw()
    assert deck.cards_remaining() == 2
    monkeypatch.setattr("random.shuffle", lambda cards: cards.reverse())
    deck.reshuffle()
    assert deck.index == 0
    assert "CardDeck" in repr(deck)


def test_board_helpers_cover_missing_property_special_tile_and_repr():
    board = Board()

    assert board.get_property_at(0) is None
    assert board.is_special_tile(0) is True
    assert board.is_special_tile(1) is False
    assert "Board(" in repr(board)


def test_ui_format_currency_and_player_card(monkeypatch, capsys):
    player = Player("A")
    player.get_out_of_jail_cards = 1

    assert ui.format_currency(1500) == "$1,500"
    ui.print_player_card(player)
    output = capsys.readouterr().out
    assert "Player" in output
    assert "Jail cards" in output


def test_ui_player_card_standings_and_board_ownership_cover_output_branches(capsys):
    board = Board()
    player = Player("A")
    player.in_jail = True
    prop = board.get_property_at(1)
    prop.owner = player
    prop.is_mortgaged = True
    player.add_property(prop)

    ui.print_player_card(Player("NoProps"))
    ui.print_standings([player])
    ui.print_board_ownership(board)
    output = capsys.readouterr().out

    assert "Properties: none" in output
    assert "[JAILED]" in output
    assert "*A" in output


def test_move_and_resolve_go_to_jail_branch():
    game = Game(["A", "B"])
    player = game.players[0]
    player.position = 27

    game._move_and_resolve(player, 3)

    assert player.in_jail is True
    assert player.position == 10


def test_move_and_resolve_income_tax_and_luxury_tax_collect_for_bank():
    game = Game(["A", "B"])
    player = game.players[0]
    start_bank = game.bank.get_balance()
    start_balance = player.balance

    player.position = 2
    game._move_and_resolve(player, 2)
    assert player.balance == start_balance - 200
    assert game.bank.get_balance() == start_bank + 200

    start_bank = game.bank.get_balance()
    start_balance = player.balance
    player.position = 36
    game._move_and_resolve(player, 2)
    assert player.balance == start_balance - 75
    assert game.bank.get_balance() == start_bank + 75


def test_move_and_resolve_free_parking_and_blank_do_not_change_balance():
    game = Game(["A", "B"])
    player = game.players[0]
    start_balance = player.balance

    player.position = 19
    game._move_and_resolve(player, 1)
    assert player.balance == start_balance

    player.position = 11
    game._move_and_resolve(player, 1)
    assert player.balance == start_balance


def test_move_and_resolve_draws_chance_and_community_chest(monkeypatch):
    game = Game(["A", "B"])
    player = game.players[0]
    cards = []
    monkeypatch.setattr(game, "_apply_card", lambda current, card: cards.append(card))

    player.position = 6
    game._move_and_resolve(player, 1)
    player.position = 1
    game._move_and_resolve(player, 1)

    assert len(cards) == 2
    assert cards[0] is not None
    assert cards[1] is not None


def test_move_and_resolve_calls_property_handler_for_property_tile(monkeypatch):
    game = Game(["A", "B"])
    player = game.players[0]
    handled = []
    monkeypatch.setattr(
        game, "_handle_property_tile", lambda current, prop: handled.append(prop.position)
    )

    player.position = 0
    game._move_and_resolve(player, 1)

    assert handled == [1]


def test_handle_property_tile_covers_buy_auction_skip_self_and_rent(monkeypatch):
    game = Game(["A", "B"])
    player, owner = game.players
    prop = game.board.get_property_at(1)
    events = []

    monkeypatch.setattr("builtins.input", lambda prompt: "b")
    monkeypatch.setattr(game, "buy_property", lambda current, current_prop: events.append("buy"))
    game._handle_property_tile(player, prop)

    monkeypatch.setattr("builtins.input", lambda prompt: "a")
    monkeypatch.setattr(game, "auction_property", lambda current_prop: events.append("auction"))
    game._handle_property_tile(player, prop)

    monkeypatch.setattr("builtins.input", lambda prompt: "s")
    game._handle_property_tile(player, prop)

    prop.owner = player
    player.add_property(prop)
    game._handle_property_tile(player, prop)

    prop.owner = owner
    owner.add_property(prop)
    monkeypatch.setattr(game, "pay_rent", lambda current, current_prop: events.append("rent"))
    game._handle_property_tile(player, prop)

    assert events == ["buy", "auction", "rent"]


def test_unmortgage_property_success_and_not_mortgaged_case():
    game = Game(["A", "B"])
    player = game.players[0]
    prop = game.board.get_property_at(1)
    prop.owner = player
    player.add_property(prop)
    prop.is_mortgaged = True
    start_balance = player.balance

    assert game.unmortgage_property(player, prop) is True
    assert player.balance == start_balance - 33
    assert game.unmortgage_property(player, prop) is False


def test_auction_property_rejects_low_and_unaffordable_bids(monkeypatch):
    game = Game(["A", "B", "C"])
    prop = game.board.get_property_at(1)
    game.players[2].balance = 10
    bids = iter([50, 55, 5000])
    monkeypatch.setattr("moneypoly.ui.safe_int_input", lambda prompt, default=0: next(bids))

    game.auction_property(prop)

    assert prop.owner == game.players[0]


def test_apply_card_move_to_non_property_only_updates_position():
    game = Game(["A", "B"])
    player = game.players[0]
    player.position = 5

    game._apply_card(player, {"description": "Move", "action": "move_to", "value": 12})

    assert player.position == 12


def test_check_bankruptcy_keeps_solvent_player_in_game():
    game = Game(["A", "B"])
    player = game.players[0]
    player.balance = 1

    game._check_bankruptcy(player)

    assert player in game.players
    assert player.is_eliminated is False


def test_run_ends_when_single_player_remains(monkeypatch):
    game = Game(["A", "B"])
    game.players = [game.players[0]]
    banners = []
    monkeypatch.setattr("moneypoly.ui.print_banner", lambda title: banners.append(title))

    game.run()

    assert "Welcome to MoneyPoly!" in banners
    assert "GAME OVER" in banners


def test_run_handles_no_players_remaining(monkeypatch, capsys):
    game = Game(["A", "B"])
    game.players.clear()
    monkeypatch.setattr("moneypoly.ui.print_banner", lambda title: None)

    game.run()

    assert "no players remaining" in capsys.readouterr().out.lower()


def test_interactive_menu_routes_choices(monkeypatch):
    game = Game(["A", "B"])
    player = game.players[0]
    choices = iter([1, 2, 3, 4, 5, 6, 200, 0])
    calls = []
    monkeypatch.setattr("moneypoly.ui.safe_int_input", lambda prompt, default=0: next(choices))
    monkeypatch.setattr("moneypoly.ui.print_standings", lambda players: calls.append("standings"))
    monkeypatch.setattr("moneypoly.ui.print_board_ownership", lambda board: calls.append("board"))
    monkeypatch.setattr(game, "_menu_mortgage", lambda current: calls.append("mortgage"))
    monkeypatch.setattr(game, "_menu_unmortgage", lambda current: calls.append("unmortgage"))
    monkeypatch.setattr(game, "_menu_trade", lambda current: calls.append("trade"))
    monkeypatch.setattr(game.bank, "give_loan", lambda current, amount: calls.append(("loan", amount)))

    game.interactive_menu(player)

    assert calls == [
        "standings",
        "board",
        "mortgage",
        "unmortgage",
        "trade",
        ("loan", 200),
    ]


def test_menu_mortgage_covers_empty_invalid_and_valid_selection(monkeypatch):
    game = Game(["A", "B"])
    player = game.players[0]
    prop = game.board.get_property_at(1)
    player.add_property(prop)
    monkeypatch.setattr("moneypoly.ui.safe_int_input", lambda prompt, default=0: 2)
    called = []
    monkeypatch.setattr(game, "mortgage_property", lambda current, current_prop: called.append(current_prop))

    game._menu_mortgage(Player("Empty"))
    game._menu_mortgage(player)

    monkeypatch.setattr("moneypoly.ui.safe_int_input", lambda prompt, default=0: 1)
    game._menu_mortgage(player)

    assert called == [prop]


def test_menu_unmortgage_covers_empty_invalid_and_valid_selection(monkeypatch):
    game = Game(["A", "B"])
    player = game.players[0]
    prop = game.board.get_property_at(1)
    prop.is_mortgaged = True
    player.add_property(prop)
    monkeypatch.setattr("moneypoly.ui.safe_int_input", lambda prompt, default=0: 2)
    called = []
    monkeypatch.setattr(game, "unmortgage_property", lambda current, current_prop: called.append(current_prop))

    game._menu_unmortgage(Player("Empty"))
    game._menu_unmortgage(player)

    monkeypatch.setattr("moneypoly.ui.safe_int_input", lambda prompt, default=0: 1)
    game._menu_unmortgage(player)

    assert called == [prop]


def test_menu_trade_covers_no_others_invalid_partner_no_properties_invalid_property_and_success(monkeypatch):
    game = Game(["A", "B"])
    seller, buyer = game.players
    prop = game.board.get_property_at(1)
    seller.add_property(prop)
    prop.owner = seller
    calls = []

    solo_game = Game(["Solo"])
    solo_game._menu_trade(solo_game.players[0])

    monkeypatch.setattr("moneypoly.ui.safe_int_input", lambda prompt, default=0: 0)
    game._menu_trade(seller)

    monkeypatch.setattr("moneypoly.ui.safe_int_input", lambda prompt, default=0: 1)
    game._menu_trade(Player("NoProps"))

    responses = iter([1, 2])
    monkeypatch.setattr("moneypoly.ui.safe_int_input", lambda prompt, default=0: next(responses))
    game._menu_trade(seller)

    responses = iter([1, 1, 75])
    monkeypatch.setattr("moneypoly.ui.safe_int_input", lambda prompt, default=0: next(responses))
    monkeypatch.setattr(
        game,
        "trade",
        lambda current_seller, current_buyer, current_prop, amount: calls.append(
            (current_seller, current_buyer, current_prop, amount)
        ),
    )
    game._menu_trade(seller)

    assert calls == [(seller, buyer, prop, 75)]
