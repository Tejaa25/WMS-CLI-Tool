import pytest


def test_invalid_command(warehouse):
    with pytest.raises(Exception):
        warehouse.handle_command("INVALID COMMAND")


def test_wrong_parts_count(warehouse):
    with pytest.raises(Exception):
        warehouse.handle_command("LOCATION REGISTER")