import light_validator


def light_spell_allowed_ingredients() -> list[str]:
    return ["earth", "air", "fire", "water"]


def light_spell_record(spell_name:str, ingredients:str ) -> str:
    if light_validator.validate_ingredients(ingredients).endswith("VALID"):
        result: str = light_validator.validate_ingredients(ingredients)
        return f"Spell recorded: {spell_name} ({result})"
    return f"Spell rejected: {spell_name} ({result})"