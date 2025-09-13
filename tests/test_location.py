import pytest
import warehouse.validations as validations

def test_register_location_success(warehouse):
    result = warehouse.handle_command("LOCATION REGISTER LA")
    assert result == "OK"
    assert "LA" in warehouse.state_manager.state["locations"]


def test_register_location_duplicate(warehouse):
    warehouse.handle_command("LOCATION REGISTER LA")
    with pytest.raises(validations.LocationError):
        warehouse.handle_command("LOCATION REGISTER LA")


def test_unregister_location_success(warehouse):
    warehouse.handle_command("LOCATION REGISTER LA")
    result = warehouse.handle_command("LOCATION UNREGISTER LA")
    assert result == "OK"
    assert "LA" not in warehouse.state_manager.state["locations"]


def test_unregister_location_with_inventory(warehouse):
    warehouse.handle_command("LOCATION REGISTER LA")
    warehouse.handle_command("INVENTORY INCREMENT LA IA 10")
    with pytest.raises(validations.LocationError):
        warehouse.handle_command("LOCATION UNREGISTER LA")
