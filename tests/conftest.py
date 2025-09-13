import tempfile
import pytest
from pathlib import Path

from warehouse.warehouse_core import Warehouse

@pytest.fixture
def state_file():
    """Fixture to create a temporary state file."""

    with tempfile.NamedTemporaryFile(delete=False) as f:
        yield Path(f.name)
    Path(f.name).unlink(missing_ok=True)
    Path(f.name + ".lock").unlink(missing_ok=True)


@pytest.fixture
def warehouse(state_file):
    """Fixture to provide a Warehouse instance."""

    return Warehouse(str(state_file))

