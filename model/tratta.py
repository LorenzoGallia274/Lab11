from dataclasses import dataclass

# PONTE TRA DAO E MODEL
@dataclass
class Tratta:
    id: int
    id_stazione1 : int
    id_stazione2 : int
    distanza : float
    tipo : str
    durata : str
    anno : int