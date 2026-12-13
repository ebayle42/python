from . import dark_validator


def dark_spell_allowed_ingredients() -> list[str]:
    return ["bats", "frogs", "arsenic", "eyeball"]


def dark_spell_record(spell_name: str, ingredients: str) -> str:
    if dark_validator.validate_ingredients(ingredients).endswith("VALID"):
        result: str = dark_validator.validate_ingredients(ingredients)
        return f"Spell recorded: {spell_name} ({result})"
    return f"Spell rejected: {spell_name} ({result})"
