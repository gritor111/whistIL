class Room:

    CAPACITY = 4  # Whist is played with 4 players

    def __init__(self, room_id: int, owner_name: str):
        self.room_id: int = room_id
        self.users: List[str] = []
        self.owner: str = owner_name

    """
    Adds a user to the room if they are not already present and the room is below capcity.
    Raises ValueError if the user is already in the room or if the room is at capacity.
    """
    def add_user(self, username: str):
        if username in self.users:
            raise ValueError("User already in room")

        if len(self.users) >= Room.CAPACITY:
            raise ValueError("Room is at capacity")

        self.users.append(username)

    """
    Removes a user from the room if they are present.
    Raises ValueError if the user is not in the room.
    """
    def remove_user(self, username: str):
        if username not in self.users:
            raise ValueError("User not in room")
        
        self.users.remove(username)