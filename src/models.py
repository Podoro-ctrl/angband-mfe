# Import py libraries for data parsing.
from dataclasses import dataclass, field
from typing import List, Set, Optional, Dict

@dataclass
class Blow:
    method: str
    effect: str
    dice: str

@dataclass
class Monster:
    name: str
    base: Optional[str] = None
    speed: Optional[int] = None
    hit_points: Optional[str] = None
    exp: Optional[int] = None
    blows: List[Blow] = field(default_factory=list)
    flags: Set[str] = field(default_factory=set)
    flags_off: Set[str] = field(default_factory=set)
    description: str = ""
    depth: Optional[int] = None
    rarity: Optional[int] = None
    
    # unused tags
    extra: Dict[str, str] = field(default_factory=dict)
