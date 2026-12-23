def calculate_level(player_xp: int) -> int:
    return player_xp // 100 + 1


def add_experience(current_xp: int, gained_xp: int) -> int:
    if gained_xp <= 0:
        raise ValueError("Gained experience must be positive")
    return current_xp + gained_xp