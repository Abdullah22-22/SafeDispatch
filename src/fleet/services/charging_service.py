from fleet.domain.charger import Charger
from fleet.domain.position import Position


# Make one charger for each position on the map
def make_chargers(positions: list[Position], slots: int) -> list[Charger]:
    chargers = []
    charger_id = 1

    for position in positions:
        charger = Charger(id=charger_id, position=position, slots=slots)
        chargers.append(charger)
        charger_id += 1

    return chargers
