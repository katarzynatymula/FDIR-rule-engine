def is_out_of_bounds(value: float, low: float, high: float) -> bool:
    if low > high:
        raise ValueError(f"low ({low}) cannot exceed high ({high})")
    return value < low or value > high
