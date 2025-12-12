from typing import List, TYPE_CHECKING
import math

if TYPE_CHECKING:
    from container import Container
    from ship import Ship

class Port:
    def __init__(self, id: int, latitude: float, longitude: float):
        self.id = id
        self.latitude = latitude
        self.longitude = longitude
        self.containers: List['Container'] = []
        self.history: List['Ship'] = []
        self.current: List['Ship'] = []
    
    def get_distance(self, other: 'Port') -> float:
        lat_diff = self.latitude - other.latitude
        lon_diff = self.longitude - other.longitude
        return math.sqrt(lat_diff**2 + lon_diff**2) * 100
    
    def incoming_ship(self, ship: 'Ship') -> None:
        if ship not in self.current:
            self.current.append(ship)
        if ship not in self.history:
            self.history.append(ship)
    
    def outgoing_ship(self, ship: 'Ship') -> None:
        if ship in self.current:
            self.current.remove(ship)
    
    def __repr__(self):
        return f"Port(id={self.id}, lat={self.latitude}, lon={self.longitude})"
