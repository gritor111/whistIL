import random
from typing import List

def gen_room_id(existing_ids: List[int]) -> int:
    """Generate a unique room ID not in existing_ids."""
    while True:
        room_id = random.randint(1000, 9999)
        if room_id not in existing_ids:
            return room_id

def validate_username(username: str) -> None:
    """Validate that the username is non-empty and alphanumeric."""

    if not isinstance(username, str):
        raise ValueError("Username must be a string")

    if len(username) == 0:
        raise ValueError("Username cannot be empty")
    
    if not username.isalnum():
        raise ValueError("Username must be alphanumeric")

def validate_room_id(room_id: int) -> None:
    """Validate that the room ID is a 4-digit integer."""

    if not isinstance(room_id, int):
        raise ValueError("Room ID must be an 4 digit integer")

    if not 1000 <= room_id <= 9999:
        raise ValueError("Room ID must be a 4 digit integer (1000-9999)")
