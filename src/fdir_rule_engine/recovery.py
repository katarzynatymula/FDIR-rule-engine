def map_fault_action(fault_active: bool, action: str) -> str:
    if not action or not action.strip():
        raise ValueError("action must be a non-empty string")
    if fault_active:
        return action
    return "NOMINAL"
