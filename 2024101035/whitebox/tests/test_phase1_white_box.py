from moneypoly.game import Game
from moneypoly.player import Player
from moneypoly.property import Property, PropertyGroup


def test_player_move_collects_salary_when_passing_go():
    player = Player("A")
    player.position = 39
    starting_balance = player.balance

    new_position = player.move(2)

    assert new_position == 1
    assert player.balance == starting_balance + 200


def test_buy_property_allows_exact_balance_purchase():
    game = Game(["A", "B"])
    player = game.players[0]
    prop = game.board.get_property_at(1)
    player.balance = prop.price

    bought = game.buy_property(player, prop)

    assert bought is True
    assert prop.owner == player
    assert prop in player.properties
    assert player.balance == 0


def test_group_bonus_rent_requires_full_ownership():
    owner = Player("Owner")
    group = PropertyGroup("Brown", "brown")
    first = Property("Mediterranean Avenue", 1, 60, 2, group)
    Property("Baltic Avenue", 3, 60, 4, group)
    first.owner = owner

    assert first.get_rent() == 2


def test_pay_rent_transfers_money_to_owner():
    game = Game(["Tenant", "Owner"])
    tenant = game.players[0]
    owner = game.players[1]
    prop = game.board.get_property_at(1)
    prop.owner = owner
    owner.add_property(prop)
    tenant_start = tenant.balance
    owner_start = owner.balance

    game.pay_rent(tenant, prop)

    assert tenant.balance == tenant_start - prop.get_rent()
    assert owner.balance == owner_start + prop.get_rent()


def test_handle_jail_turn_paying_fine_deducts_player_balance(monkeypatch):
    game = Game(["A", "B"])
    player = game.players[0]
    player.in_jail = True
    player.jail_turns = 1
    start_balance = player.balance

    responses = iter([True])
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


def test_find_winner_uses_highest_net_worth():
    game = Game(["A", "B"])
    low, high = game.players
    low.balance = 100
    high.balance = 2000

    winner = game.find_winner()

    assert winner == high


def test_play_turn_jail_branch_handles_turn_and_advances(monkeypatch):
    game = Game(["A", "B"])
    current = game.current_player()
    current.in_jail = True
    called = []
    monkeypatch.setattr(game, "_handle_jail_turn", lambda player: called.append(player))

    game.play_turn()

    assert called == [current]
    assert game.current_index == 1
    assert game.turn_number == 1


def test_play_turn_triple_doubles_branch_sends_player_to_jail(monkeypatch):
    game = Game(["A", "B"])
    current = game.current_player()
    game.dice.doubles_streak = 2

    def rigged_roll():
        game.dice.doubles_streak += 1
        return 8

    monkeypatch.setattr(game.dice, "roll", rigged_roll)
    monkeypatch.setattr(game.dice, "describe", lambda: "4 + 4 = 8")
    monkeypatch.setattr(game.dice, "is_doubles", lambda: True)
    moves = []
    monkeypatch.setattr(game, "_move_and_resolve", lambda player, steps: moves.append((player, steps)))

    game.play_turn()

    assert current.in_jail is True
    assert current.position == 10
    assert moves == []
    assert game.current_index == 1
    assert game.turn_number == 1


def test_play_turn_doubles_branch_keeps_same_player(monkeypatch):
    game = Game(["A", "B"])
    current = game.current_player()
    monkeypatch.setattr(game.dice, "roll", lambda: 6)
    monkeypatch.setattr(game.dice, "describe", lambda: "3 + 3 = 6")
    game.dice.doubles_streak = 1
    monkeypatch.setattr(game.dice, "is_doubles", lambda: True)
    moves = []
    monkeypatch.setattr(game, "_move_and_resolve", lambda player, steps: moves.append((player, steps)))

    game.play_turn()

    assert moves == [(current, 6)]
    assert game.current_index == 0
    assert game.turn_number == 0


def test_play_turn_normal_branch_advances_turn(monkeypatch):
    game = Game(["A", "B"])
    current = game.current_player()
    monkeypatch.setattr(game.dice, "roll", lambda: 7)
    monkeypatch.setattr(game.dice, "describe", lambda: "3 + 4 = 7")
    game.dice.doubles_streak = 0
    monkeypatch.setattr(game.dice, "is_doubles", lambda: False)
    moves = []
    monkeypatch.setattr(game, "_move_and_resolve", lambda player, steps: moves.append((player, steps)))

    game.play_turn()

    assert moves == [(current, 7)]
    assert game.current_index == 1
    assert game.turn_number == 1


def test_bankruptcy_releases_properties_and_removes_player():
    game = Game(["A", "B"])
    player = game.players[0]
    prop = game.board.get_property_at(1)
    prop.owner = player
    prop.is_mortgaged = True
    player.add_property(prop)
    player.balance = 0

    game._check_bankruptcy(player)

    assert player.is_eliminated is True
    assert player not in game.players
    assert prop.owner is None
    assert prop.is_mortgaged is False
