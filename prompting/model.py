from typing import Protocol
from dataclasses import dataclass

@dataclass
class ModelMeta:
    id: str
    access_type: str

class Model(Protocol):
    
    def prompt(self, message: str) -> str | None:
        ...
    
    def get_meta(self) -> ModelMeta:
        ...
    