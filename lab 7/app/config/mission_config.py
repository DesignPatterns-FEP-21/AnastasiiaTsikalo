from dataclasses import dataclass
from typing import Dict, Tuple


@dataclass
class MissionConfig:
    mission_id: str
    mission_type: str
    environment_type: str
    platform_type: str
    mode: str
    target_area: Tuple[float, float]
    base_area: Tuple[float, float]
    thresholds: Dict
    behavior_params: Dict