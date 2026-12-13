import light_spellbook


def validate_ingredients(ingredients: str) -> str:
    if ingredients.lower() in light_spellbook.light_spell_allowed_ingredients():
        return f"{ingredients} - VALID"
    return f"{ingredients} - INVALID"