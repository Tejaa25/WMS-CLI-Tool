from warehouse.managers import StateManager


def test_state_manager_initial_empty(state_file):
    """Test the file state is initially empty or not."""

    sm = StateManager(str(state_file))
    assert sm.state == {"locations": {}}

def test_state_manager_save_and_load(state_file):
    """Test file state save and load functions."""

    sm = StateManager(str(state_file))
    sm.state["locations"]["LA"] = {"IA": 5}
    sm.save_state()

    sm2 = StateManager(str(state_file))
    assert sm2.state["locations"]["LA"]["IA"] == 5
