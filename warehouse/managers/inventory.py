from warehouse.helpers import check_location_exists, validate_id, validate_qty
from warehouse.validations import InventoryError



class InventoryManager:
    """
    Handles inventory operations such as incrementing, decrementing, transferring, and observing inventory.
    """

    def __init__(self, state, state_manager):
        """Initializes the inventory manager with a state and state manager."""

        self.state = state
        self.state_manager = state_manager

    def increment(self, parts: list[str]):
        """Increases the quantity of a specific item in a location's inventory."""

        loc, item, qty_s = parts[2], parts[3], parts[4]
        validate_id(loc, "location")
        validate_id(item, "item")
        check_location_exists(location=loc, available_locations=self.state["locations"])
        qty = validate_qty(qty_s)
        inv = self.state["locations"][loc]
        inv[item] = inv.get(item, 0) + qty
        self.state_manager.save_state()
        return "OK"

    def decrement(self, parts: list[str]):
        """Decreases the quantity of a specific item in a location's inventory."""

        loc, item, qty_s = parts[2], parts[3], parts[4]
        validate_id(loc, "location")
        validate_id(item, "item")
        check_location_exists(location=loc, available_locations=self.state["locations"])
        qty = validate_qty(qty_s)
        qty = int(qty)
        inv = self.state["locations"][loc]
        if item not in inv:
            raise InventoryError(f"Item '{item}' does not exist in location {loc}")
        if inv[item] < qty:
            raise InventoryError(f"Insufficient quantity of item {item} in location {loc} (has {inv[item]})")
        inv[item] -= qty
        if inv[item] == 0:
            del inv[item]
        self.state_manager.save_state()
        return "OK"

    def transfer(self, parts: list[str]):
        """Transfers a specified quantity of an item from one location to another."""

        src, dest, item, qty_s = parts[2], parts[3], parts[4], parts[5]
        validate_id(src, "location")
        validate_id(dest, "location")
        validate_id(item, "item")
        qty = validate_qty(qty_s)
        check_location_exists(location=src, available_locations=self.state["locations"])
        check_location_exists(location=dest, available_locations=self.state["locations"])
        qty = int(qty)
        inv_src = self.state["locations"][src]
        if item not in inv_src or inv_src[item] < qty:
            inv_current_qty = inv_src.get(item, 0)
            raise InventoryError(f"Insufficient quantity of item {item} in location {src} (has {inv_current_qty})")
        inv_src[item] -= qty
        if inv_src[item] == 0:
            del inv_src[item]
        inv_dest = self.state["locations"][dest]
        inv_dest[item] = inv_dest.get(item, 0) + qty
        self.state_manager.save_state()
        return "OK"

    def observe(self, parts: list[str]):
        """Returns the inventory of a specified location."""

        loc = parts[2]
        validate_id(loc, "location")
        check_location_exists(location=loc, available_locations=self.state["locations"])
        inv = self.state["locations"][loc]
        if not inv:
            return "EMPTY"
        lines = [f"ITEM {k} {v}" for k, v in sorted(inv.items())]
        return "\n".join(lines)
