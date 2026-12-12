from .. import elements
from alchemy import potions


def lead_to_gold() -> str:
    return (
        f"Recipe transmuting Lead to Gold: brew "
        f"'{elements.create_air()}' "
        f"and '{potions.strength_potion()}' "
        f"mixed with '{potions.elements.create_fire()}'"
    )
