from typing import List
from container import Container, HeavyContainer, RefrigeratedContainer, LiquidContainer

class Ship:
    def __init__(self, id: int, port, weight_capacity: int, 
                 container_limit: int, heavy_limit: int, refrigerated_limit: int,
                 liquid_limit: int, fuel_per_km: float):
        self.id = id
        self.fuel = 0.0
        self.current_port = port
        self.weight_capacity = weight_capacity
        self.container_limit = container_limit
        self.heavy_limit = heavy_limit
        self.refrigerated_limit = refrigerated_limit
        self.liquid_limit = liquid_limit
        self.fuel_per_km = fuel_per_km
        self.containers: List[Container] = []
        
        port.incoming_ship(self)
    
    def get_current_containers(self) -> List[Container]:
        return sorted(self.containers, key=lambda x: x.id)
    
    def _can_load(self, container: Container) -> bool:
        current_weight = sum(c.weight for c in self.containers)
        if current_weight + container.weight > self.weight_capacity:
            return False
        
        if len(self.containers) >= self.container_limit:
            return False
        
        heavy_count = sum(1 for c in self.containers if isinstance(c, HeavyContainer))
        refrigerated_count = sum(1 for c in self.containers if isinstance(c, RefrigeratedContainer))
        liquid_count = sum(1 for c in self.containers if isinstance(c, LiquidContainer))
        
        if isinstance(container, HeavyContainer):
            if heavy_count >= self.heavy_limit:
                return False
            if isinstance(container, RefrigeratedContainer):
                if refrigerated_count >= self.refrigerated_limit:
                    return False
            elif isinstance(container, LiquidContainer):
                if liquid_count >= self.liquid_limit:
                    return False
        return True
    
    def load(self, container: Container) -> bool:
        if container in self.current_port.containers and self._can_load(container):
            self.containers.append(container)
            self.current_port.containers.remove(container)
            return True
        return False
    
    def unload(self, container: Container) -> bool:
        if container in self.containers:
            self.containers.remove(container)
            self.current_port.containers.append(container)
            return True
        return False
    
    def sail_to(self, port) -> bool:
        distance = self.current_port.get_distance(port)
        base_fuel = distance * self.fuel_per_km
        container_fuel = sum(c.consumption() for c in self.containers)
        total_fuel_needed = base_fuel + container_fuel
        
        if self.fuel >= total_fuel_needed:
            self.current_port.outgoing_ship(self)
            self.fuel -= total_fuel_needed
            self.current_port = port
            port.incoming_ship(self)
            return True
        return False
    
    def refuel(self, amount: float) -> None:
        self.fuel += amount
    
    def __repr__(self):
        return f"Ship(id={self.id}, fuel={self.fuel:.2f}, port={self.current_port.id})"
