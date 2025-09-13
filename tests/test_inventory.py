import pytest

import warehouse.validations as validations


def test_increment_success(warehouse):
    warehouse.handle_command("LOCATION REGISTER LA")
    result = warehouse.handle_command("INVENTORY INCREMENT LA IA 10")
    assert result == "OK"
    assert warehouse.state_manager.state["locations"]["LA"]["IA"] == 10


def test_decrement_success(warehouse):
    warehouse.handle_command("LOCATION REGISTER LA")
    warehouse.handle_command("INVENTORY INCREMENT LA IA 10")
    result = warehouse.handle_command("INVENTORY DECREMENT LA IA 5")
    assert result == "OK"
    assert warehouse.state_manager.state["locations"]["LA"]["IA"] == 5


def test_decrement_item_not_found(warehouse):
    warehouse.handle_command("LOCATION REGISTER LA")
    with pytest.raises(validations.InventoryError):
        warehouse.handle_command("INVENTORY DECREMENT LA IA 5")


def test_decrement_insufficient_qty(warehouse):
    warehouse.handle_command("LOCATION REGISTER LA")
    warehouse.handle_command("INVENTORY INCREMENT LA IA 2")
    with pytest.raises(validations.InventoryError):
        warehouse.handle_command("INVENTORY DECREMENT LA IA 5")


def test_transfer_success(warehouse):
    warehouse.handle_command("LOCATION REGISTER LA")
    warehouse.handle_command("LOCATION REGISTER LB")
    warehouse.handle_command("INVENTORY INCREMENT LA IA 10")
    result = warehouse.handle_command("INVENTORY TRANSFER LA LB IA 5")
    assert result == "OK"
    assert warehouse.state_manager.state["locations"]["LA"]["IA"] == 5
    assert warehouse.state_manager.state["locations"]["LB"]["IA"] == 5


def test_transfer_insufficient_qty(warehouse):
    warehouse.handle_command("LOCATION REGISTER LA")
    warehouse.handle_command("LOCATION REGISTER LB")
    warehouse.handle_command("INVENTORY INCREMENT LA IA 2")
    with pytest.raises(validations.InventoryError):
        warehouse.handle_command("INVENTORY TRANSFER LA LB IA 10")


def test_observe_with_items(warehouse):
    warehouse.handle_command("LOCATION REGISTER LA")
    warehouse.handle_command("INVENTORY INCREMENT LA IA 3")
    warehouse.handle_command("INVENTORY INCREMENT LA IB 2")
    result = warehouse.handle_command("INVENTORY OBSERVE LA")
    expected = "ITEM IA 3\nITEM IB 2"
    assert result == expected


def test_observe_empty_location(warehouse):
    warehouse.handle_command("LOCATION REGISTER LA")
    result = warehouse.handle_command("INVENTORY OBSERVE LA")
    assert result == "EMPTY"
