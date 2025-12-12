import unittest
import json
import os
import tempfile
import sys


sys.path.append(os.path.dirname(os.path.abspath(__file__)))

from main import PortSystem
from container import BasicContainer, HeavyContainer
from port import Port

class TestPortSystem(unittest.TestCase):
    
    def test_basic_functionality(self):
        system = PortSystem()
        
        port = system.create_port(40.71, -74.01)
        self.assertEqual(port.id, 0)
        
    
        basic = system.create_container(2000)
        heavy = system.create_container(4000)
        refrigerated = system.create_container(3000, "R")
        liquid = system.create_container(3000, "L")
        
        self.assertIsInstance(basic, BasicContainer)
        self.assertIsInstance(heavy, HeavyContainer)
        
        ship = system.create_ship(
            port_id=0,
            weight_capacity=10000,
            container_limit=5,
            heavy_limit=2,
            refrigerated_limit=1,
            liquid_limit=1,
            fuel_per_km=2.5
        )
        
        self.assertEqual(ship.id, 0)

if __name__ == '__main__':
    unittest.main(verbosity=2)