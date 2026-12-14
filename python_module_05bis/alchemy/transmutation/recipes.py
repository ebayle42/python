from elements import create_fire
from .. import create_air
from alchemy import potions


def lead_to_gold() -> str:
    return (
        f"Recipe transmuting Lead to Gold: brew "
        f"'{create_air()}' "
        f"and '{potions.strength_potion()}' "
        f"mixed with '{create_fire()}'"
    )
