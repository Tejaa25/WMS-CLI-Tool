import sys
import argparse
import re

from warehouse.validations import LocationError, InventoryError, WarehouseError
from warehouse.warehouse_core import Warehouse

ID_RE = re.compile(r"^[A-Za-z0-9]+$")
STATE_FILE = "./warehouse/data/warehouse_state.json"


def parse_args():
    """Parse command-line arguments."""

    parser = argparse.ArgumentParser(description="Warehouse management system")
    parser.add_argument(
        "--state-file", 
        type=str, 
        default=STATE_FILE, 
        help="Path to the file where warehouse state is stored"
    )
    return parser.parse_args()

def main():
    sys.stdout.write("Tool initialized successfully. Beginning command execution...\n")
    args = parse_args()
    for line in sys.stdin:
        # creating new object for handling concurrency.
        warehouse_obj = Warehouse(args.state_file)
        line = line.strip()
        if not line:
            continue
        try:
            output = warehouse_obj.handle_command(line)
            sys.stdout.write(f"{output}\n")
        except InventoryError as e:
            sys.stdout.write(F"InventoryError: {e}\n")
        except LocationError as e:
            sys.stdout.write(F"LocationError: {e}\n")
        except WarehouseError as e:
            sys.stdout.write(F"WarehouseError: {e}\n")
        except Exception as e:
            sys.stdout.write(F"ERR: {e}\n")



if __name__ == "__main__":
    main()
