import re

import warehouse.validations as validations

ID_RE = re.compile(r"^[A-Za-z0-9]+$")

def validate_id(identifier: str, what: str):
    if not identifier or not ID_RE.match(identifier):
        raise validations.WarehouseError(f"Invalid {what} '{identifier}' (must be letters and numbers)")

def validate_qty(qty_str: str):
    try:
        q = int(qty_str)
    except validations.InventoryError as e:
        raise validations.InventoryError(f"Invalid quantity - {e}")
    if q <= 0:
        raise validations.InventoryError("Quantity must be a positive number")
    return q

def validate_parts_count(parts: list[str], length: int, expected_command: str):
    if len(parts) != length:
        raise validations.WarehouseError(f"Invalid command. Expected format: {expected_command}")
    return True

def check_location_exists(location: str, available_locations: dict[str: dict]):
    if location not in available_locations:
        raise validations.LocationError(f"Location '{location}' does not exist")
    return True