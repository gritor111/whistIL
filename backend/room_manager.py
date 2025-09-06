from room import Room
from utils import gen_room_id
from typing import Dict

class RoomManager:

    _instance = None  # class-level private variable to hold the singleton

    MAX_ROOMS = 100

    def __new__(cls, *args, **kwargs):
        if cls._instance is None:
            cls._instance = super(RoomManager, cls).__new__(cls)

        return cls._instance

    def __init__(self):
        # Prevent reinitialization on subsequent calls
        if not hasattr(self, 'rooms'):
            self.rooms: Dict[int, Room] = {}

    """
    Creates a new room with the given name and owner.
    Raises ValueError if the maximum number of rooms has been reached.
    Returns the ID of the newly created room.
    """
    def create_room(self, owner_name: str) -> int:
        if len(self.rooms) >= RoomManager.MAX_ROOMS:
            raise ValueError("Maximum number of rooms reached")

        room_id = gen_room_id(self.rooms) # Generate a unique room ID
        new_room = Room(room_id, room_name, owner_name)
        
        new_room.add_user(owner_name)
        self.rooms[room_id] = new_room
        print(f"Room with ID {room_id} created by '{owner_name}'")
        
        return room_id

    """ 
    Adds a user to the specified room.
    Raises ValueError if the room does not exist or if adding the user fails.
    """
    def join_room(self, room_id: int, username: str) -> None:
        if room_id not in self.rooms:
            raise ValueError("Room does not exist")
        
        room = self.rooms[room_id]
        room.add_user(username)
        print(f"User '{username}' joined room '{room.name}' with ID {room_id}")
        

        