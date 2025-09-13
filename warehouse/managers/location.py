from warehouse.helpers import check_location_exists, validate_id
from warehouse.validations import LocationError


class LocationManager:
    """Manages location registration and unregistration in the state."""

    def __init__(self, state, state_manager):
        """Initializes the location manager with a state and state manager."""

        self.state = state
        self.state_manager = state_manager

    def register(self, parts: list[str]):
        """Registers a new location in the state."""

        loc = parts[2]
        validate_id(loc, "location")
        if loc in self.state["locations"]:
            raise LocationError(f"Location '{loc}' already exists")
        self.state["locations"][loc] = {}
        self.state_manager.save_state()
        return "OK"

    def unregister(self, parts: list[str]):
        """Unregisters a location from the state if it has no inventory."""

        loc = parts[2]
        validate_id(loc, "location")
        check_location_exists(location=loc, available_locations=self.state["locations"])
        if self.state["locations"][loc]:
            raise LocationError(f"Location '{loc}' has inventories")
        del self.state["locations"][loc]
        self.state_manager.save_state()
        return "OK"
