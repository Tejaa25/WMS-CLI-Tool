import json
import csv
from filelock import FileLock
from pathlib import Path

class StateManager:
    """
    Manages loading and saving application state from a JSON file, with file locking for concurrency.
    """

    def __init__(self, state_file: str):
        """Initializes the state manager with a given state file and lock."""

        self.state_file = Path(state_file)
        self.lock = FileLock(f"{state_file}.lock")
        self.state = self._load_state()

    def _load_state(self):
        """Load the state from the file, or returns an empty state if the file doesn't exist."""

        if self.state_file.exists():
            try:
                with self.lock:
                    with open(self.state_file, "r") as f:
                        return json.load(f)
            except (json.JSONDecodeError, OSError):
                return {"locations": {}} # Corrupted or unreadable file → reset
        return {"locations": {}}

    def save_state(self):
        """Saves the current state to the state file with proper locking."""

        with self.lock:
            with open(self.state_file, "w") as f:
                json.dump(self.state, f, indent=2)

    def export_all(self, parts: list[str]):
        """Function to export the data in the provided file."""

        # EXPORT JSON <path>  or EXPORT CSV <path>
        if len(parts) != 3:
            return "ERR: Invalid command"
        fmt = parts[1]  # should be EXPORT
        out_path = parts[2]
        out = Path(out_path)
        state = self._load_state()
        if fmt == "JSON":
            with open(out, "w") as f:
                json.dump(state, f, indent=2)
            return "OK"
        elif fmt == "CSV":
            # CSV: location,item,quantity per row
            with open(out, "w", newline="") as f:
                w = csv.writer(f)
                w.writerow(["location", "item", "quantity"])
                for loc, inv in state.get("locations", {}).items():
                    for item, qty in inv.items():
                        w.writerow([loc, item, qty])
            return "OK"
        return "ERR: Unsupported format. Expected format: EXPORT JSON <path>  or EXPORT CSV <path>"

    def import_all(self, parts: list[str]):
        """Function to import the data from the provided file."""

        # IMPORT JSON <path> or IMPORT CSV <path>
        if len(parts) != 3:
            return "ERR: Invalid command"
        fmt = parts[1]
        in_path = parts[2]
        inp = Path(in_path)
        if not inp.exists():
            return f"ERR: File '{in_path}' does not exist"
        if fmt == "JSON":
            with self.lock:
                with open(inp, "r") as f:
                    data = json.load(f)
                # basic validation
                if "locations" not in data:
                    return "ERR: Invalid JSON format (missing 'locations')"
                # atomic replace
                self.state = data
                self.save_state()
            return "OK"
        elif fmt == "CSV":
            new_state = {"locations": {}}
            with open(inp, "r", newline="") as f:
                reader = csv.DictReader(f)
                for row in reader:
                    loc = row.get("location")
                    item = row.get("item")
                    qty = int(row.get("quantity", "0"))
                    if loc not in new_state["locations"]:
                        new_state["locations"][loc] = {}
                    new_state["locations"][loc][item] = new_state["locations"][loc].get(item, 0) + qty
            self.state=new_state
            self.save_state()
            return "OK"
        return "ERR: Unsupported format. Expected format: IMPORT JSON <path>  or IMPORT CSV <path>"
