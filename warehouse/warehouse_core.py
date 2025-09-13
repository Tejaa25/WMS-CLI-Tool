import re

from warehouse.managers import StateManager, InventoryManager, LocationManager
from warehouse.helpers import validate_parts_count
from warehouse.validations import WarehouseError, InventoryError, LocationError

ID_RE = re.compile(r"^[A-Za-z0-9]+$")


class Warehouse:
    """
    Manages the core operations of the warehouse,
    including handling commands for locations and inventory.
    """

    def __init__(self, state_file: str):
        """
        Initializes the warehouse with a state file, and sets up location and inventory managers.
        """


        state_manager = StateManager(state_file=state_file)
        self.state_manager = state_manager
        self.location_manager = LocationManager(state_manager.state, state_manager)
        self.inventory_manager = InventoryManager(state_manager.state, state_manager)

    def handle_command(self, line: str) -> str:
        """Parse and execute a single-line command, return appropriate response string."""

        parts = line.split()
        if len(parts) < 2:
            raise Exception("Invalid command")
        group = parts[0]
        cmd = parts[1]

        try:
            if group == "LOCATION" and cmd == "REGISTER":
                validate_parts_count(parts=parts, length=3, expected_command="LOCATION REGISTER <LOCATION_ID>")
                return self.location_manager.register(parts)
            elif group == "LOCATION" and cmd == "UNREGISTER":
                validate_parts_count(parts=parts, length=3, expected_command="LOCATION UNREGISTER <LOCATION_ID>")
                return self.location_manager.unregister(parts)
            elif group == "INVENTORY" and cmd == "INCREMENT":
                validate_parts_count(parts=parts, length=5, expected_command="INVENTORY INCREMENT <LOCATION_ID> <ITEM_ID> <QUANTITY>")    
                return self.inventory_manager.increment(parts)
            elif group == "INVENTORY" and cmd == "DECREMENT":
                validate_parts_count(parts=parts, length=5, expected_command="INVENTORY DECREMENT <LOCATION_ID> <ITEM_ID> <QUANTITY>")
                return self.inventory_manager.decrement(parts)
            elif group == "INVENTORY" and cmd == "TRANSFER":
                validate_parts_count(parts=parts, length=6, expected_command="INVENTORY TRANSFER <SRC_LOCATION_ID> <DEST_LOCATION_ID> <ITEM_ID> <QUANTITY>")
                return self.inventory_manager.transfer(parts)
            elif group == "INVENTORY" and cmd == "OBSERVE":
                validate_parts_count(parts=parts, length=3, expected_command="INVENTORY OBSERVE <LOCATION_ID>")
                return self.inventory_manager.observe(parts)
            elif group == "EXPORT":
                return self.state_manager.export_all(parts)
            elif group == "IMPORT":
                return self.state_manager.import_all(parts)
        except InventoryError as exc:
            raise InventoryError(f"{exc}")
        except LocationError as exc:
            raise LocationError(f"{exc}")
        except WarehouseError as exc:
            raise WarehouseError(f"{exc}")
        raise Exception("Invalid command")
