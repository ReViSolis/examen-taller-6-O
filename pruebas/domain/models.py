from dataclasses import dataclass

@dataclass
class Orden:
    producto:   str
    cantidad:    str
    id:       int | None = None