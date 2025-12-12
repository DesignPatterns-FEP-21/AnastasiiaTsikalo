import json
import sys
from typing import Dict, Any
from container import Container, BasicContainer, HeavyContainer, RefrigeratedContainer, LiquidContainer
from port import Port
from ship import Ship

class PortSystem:
    def __init__(self):
        self.ports: Dict[int, Port] = {}
        self.ships: Dict[int, Ship] = {}
        self.containers: Dict[int, Container] = {}
        self.next_ids = {'port': 0, 'ship': 0, 'container': 0}
    
    def create_container(self, weight: int, type: str = None) -> Container:
        container_id = self.next_ids['container']
        self.next_ids['container'] += 1
        
        if type == "R":
            container = RefrigeratedContainer(container_id, weight)
        elif type == "L":
            container = LiquidContainer(container_id, weight)
        elif weight <= 3000:
            container = BasicContainer(container_id, weight)
        else:
            container = HeavyContainer(container_id, weight)
        
        self.containers[container_id] = container
        return container
    
    def create_ship(self, port_id: int, **limits) -> Ship:
        ship_id = self.next_ids['ship']
        self.next_ids['ship'] += 1
        
        port = self.ports.get(port_id)
        if not port:
            raise ValueError(f"Port {port_id} not found")
        
        ship = Ship(ship_id, port, **limits)
        self.ships[ship_id] = ship
        return ship
    
    def create_port(self, lat: float, lon: float) -> Port:
        port_id = self.next_ids['port']
        self.next_ids['port'] += 1
        
        port = Port(port_id, lat, lon)
        self.ports[port_id] = port
        return port
    
    def load_container(self, ship_id: int, container_id: int) -> bool:
        ship = self.ships.get(ship_id)
        container = self.containers.get(container_id)
        if not ship or not container:
            return False
        if container not in ship.current_port.containers:
            ship.current_port.containers.append(container)
        return ship.load(container)
    
    def unload_container(self, ship_id: int, container_id: int) -> bool:
        ship = self.ships.get(ship_id)
        container = self.containers.get(container_id)
        return ship and container and ship.unload(container)
    
    def sail_ship(self, ship_id: int, port_id: int) -> bool:
        ship = self.ships.get(ship_id)
        port = self.ports.get(port_id)
        return ship and port and ship.sail_to(port)
    
    def refuel_ship(self, ship_id: int, amount: float) -> None:
        if ship := self.ships.get(ship_id):
            ship.refuel(amount)
    
    def generate_output(self) -> Dict[str, Any]:
        output = {}
        for port_id in sorted(self.ports.keys()):
            port = self.ports[port_id]
            port_data = {
                "lat": round(port.latitude, 2),
                "lon": round(port.longitude, 2),
                "basic_container": sorted([c.id for c in port.containers if isinstance(c, BasicContainer)]),
                "heavy_container": sorted([c.id for c in port.containers if isinstance(c, HeavyContainer) 
                                         and not isinstance(c, (RefrigeratedContainer, LiquidContainer))]),
                "refrigerated_container": sorted([c.id for c in port.containers if isinstance(c, RefrigeratedContainer)]),
                "liquid_container": sorted([c.id for c in port.containers if isinstance(c, LiquidContainer)])
            }
            for ship in sorted(port.current, key=lambda x: x.id):
                containers = ship.get_current_containers()
                ship_data = {
                    "fuel_left": round(ship.fuel, 2),
                    "basic_container": sorted([c.id for c in containers if isinstance(c, BasicContainer)]),
                    "heavy_container": sorted([c.id for c in containers if isinstance(c, HeavyContainer) 
                                             and not isinstance(c, (RefrigeratedContainer, LiquidContainer))]),
                    "refrigerated_container": sorted([c.id for c in containers if isinstance(c, RefrigeratedContainer)]),
                    "liquid_container": sorted([c.id for c in containers if isinstance(c, LiquidContainer)])
                }
                port_data[f"ship_{ship.id}"] = ship_data
            output[f"Port {port_id}"] = port_data
        return output

def process_json_input(input_file: str, output_file: str):
    with open(input_file, 'r') as f:
        data = json.load(f)
    
    system = PortSystem()
    

    for port_info in data.get("ports", []):
        system.create_port(port_info["latitude"], port_info["longitude"])
    
    for container_info in data.get("containers", []):
        system.create_container(container_info["weight"], container_info.get("type"))
    
    
    for container in system.containers.values():
        system.ports[0].containers.append(container)
    
  
    for ship_info in data.get("ships", []):
        system.create_ship(
            port_id=ship_info["port_id"],
            weight_capacity=ship_info["total_weight_capacity"],
            container_limit=ship_info["max_number_of_all_containers"],
            heavy_limit=ship_info["max_number_of_heavy_containers"],
            refrigerated_limit=ship_info["max_number_of_refrigerated_containers"],
            liquid_limit=ship_info["max_number_of_liquid_containers"],
            fuel_per_km=ship_info["fuel_consumption_per_km"]
        )
    
    
    for action in data.get("actions", []):
        if action["type"] == "load":
            system.load_container(action["ship_id"], action["container_id"])
        elif action["type"] == "unload":
            system.unload_container(action["ship_id"], action["container_id"])
        elif action["type"] == "sail":
            system.sail_ship(action["ship_id"], action["port_id"])
        elif action["type"] == "refuel":
            system.refuel_ship(action["ship_id"], action["fuel_amount"])
    
   
    output = system.generate_output()
    
    with open(output_file, 'w') as f:
        json.dump(output, f, indent=2)
    
    print(f"Done! Output saved to {output_file}")

if __name__ == "__main__":
    if len(sys.argv) != 3:
        print("Usage: python main.py input.json output.json")
        sys.exit(1)
    process_json_input(sys.argv[1], sys.argv[2])
