![OUROBOROS](https://github.com/ebayle42/python/blob/master/ouroboros.gif)

*This repository has been created as part of the 42 curriculum by ebayle.*

# python

## Description

This repository is all you have to know about the Python Module in 42 curriculum

## Modules

- `python_module_00`    : First module of python, Python Fundamentals Through Garden Data
- `python_module_01`    : Second module of python, Object-Oriented Garden Systems
- `python_module_02`    : Third module of python, Data Engineering for Smart Agriculture
- `python_module_03`    : Fourth module of python, Mastering Python Collections
- `python_module_04`    : Fifth module of python, Digital Preservation in the Cyber Archives
- `python_module_05`    : Sixth module of python, Polymorphic Data Streams in the Digital Matrix
- `python_module_05bis` : Sixth bis module of python, Packages, Environments and the Alchemist’s Toolchain
- `python_module_06bis` : Seventh bis module of python, from Data Streams to Battle Strategies
- `python_module_09`    : Tenth module of python, Discover Pydantic Models & Validation
- `python_module_10`    : Eleventh module of python, python fundamentals through garden data

## Instructions

Compile:

```sh
python3 main.py
```

Run mypy:

```sh
mypy main.py
```

Run flake8
```sh
flake8 main.py
```

Run pyvision:

```sh
pyvision -m 00
```

## Details

### python_module_00 — Python Fundamentals Through Garden Data

<details>
<summary><b>ex0</b> — ft_hello_garden.py</summary>

| | |
|---|---|
| **Exercise** | `ex0` |
| **Directory** | `python_module_00/ex0/` |
| **File(s)** | `ft_hello_garden.py` |
| **Function / Class** | `ft_hello_garden()` |
| **Description** | Prints `Hello, Garden Community!` |
| **Concepts** | Defining a function, `print()` |

</details>

<details>
<summary><b>ex1</b> — ft_garden_name.py</summary>

| | |
|---|---|
| **Exercise** | `ex1` |
| **Directory** | `python_module_00/ex1/` |
| **File(s)** | `ft_garden_name.py` |
| **Function / Class** | `ft_garden_name()` |
| **Description** | Asks for a garden name and prints it with its status |
| **Concepts** | `input()`, printing multiple values |

</details>

<details>
<summary><b>ex2</b> — ft_plot_area.py</summary>

| | |
|---|---|
| **Exercise** | `ex2` |
| **Directory** | `python_module_00/ex2/` |
| **File(s)** | `ft_plot_area.py` |
| **Function / Class** | `ft_plot_area()` |
| **Description** | Reads a length and a width and prints the plot area |
| **Concepts** | Casting with `int()`, arithmetic |

</details>

<details>
<summary><b>ex3</b> — ft_harvest_total.py</summary>

| | |
|---|---|
| **Exercise** | `ex3` |
| **Directory** | `python_module_00/ex3/` |
| **File(s)** | `ft_harvest_total.py` |
| **Function / Class** | `ft_harvest_total()` |
| **Description** | Reads the harvest of 3 days and prints the total |
| **Concepts** | Multiple inputs, addition |

</details>

<details>
<summary><b>ex4</b> — ft_plant_age.py</summary>

| | |
|---|---|
| **Exercise** | `ex4` |
| **Directory** | `python_module_00/ex4/` |
| **File(s)** | `ft_plant_age.py` |
| **Function / Class** | `ft_plant_age()` |
| **Description** | Tells if a plant is ready to harvest (age > 60 days) |
| **Concepts** | `if` / `else` conditions |

</details>

<details>
<summary><b>ex5</b> — ft_water_reminder.py</summary>

| | |
|---|---|
| **Exercise** | `ex5` |
| **Directory** | `python_module_00/ex5/` |
| **File(s)** | `ft_water_reminder.py` |
| **Function / Class** | `ft_water_reminder()` |
| **Description** | Reminds to water the plants if the last watering was more than 2 days ago |
| **Concepts** | Conditions, comparison operators |

</details>

<details>
<summary><b>ex6</b> — ft_count_harvest_iterative.py / ft_count_harvest_recursive.py</summary>

| | |
|---|---|
| **Exercise** | `ex6` |
| **Directory** | `python_module_00/ex6/` |
| **File(s)** | `ft_count_harvest_iterative.py`<br>`ft_count_harvest_recursive.py` |
| **Function / Class** | `ft_count_harvest_iterative()`<br>`ft_count_harvest_recursive()` |
| **Description** | Counts the days until harvest then prints `Harvest time!`, once with a `for` loop and once with a nested recursive function |
| **Concepts** | `for` + `range()`, recursion |

</details>

<details>
<summary><b>ex7</b> — ft_seed_inventory.py</summary>

| | |
|---|---|
| **Exercise** | `ex7` |
| **Directory** | `python_module_00/ex7/` |
| **File(s)** | `ft_seed_inventory.py` |
| **Function / Class** | `ft_seed_inventory(seed_type, quantity, unit)` |
| **Description** | Prints the seed inventory depending on the unit (`packets`, `grams`, `area`) |
| **Concepts** | Type hints, `if` / `elif` / `else`, f-strings, `str.capitalize()` |

</details>

### python_module_01 — Object-Oriented Garden Systems

<details>
<summary><b>ex0</b> — ft_garden_intro.py</summary>

| | |
|---|---|
| **Exercise** | `ex0` |
| **Directory** | `python_module_01/ex0/` |
| **File(s)** | `ft_garden_intro.py` |
| **Function / Class** | `presentation(name, height, age)` |
| **Description** | Displays a plant's information |
| **Concepts** | `if __name__ == "__main__":`, f-strings |

</details>

<details>
<summary><b>ex1</b> — ft_garden_data.py</summary>

| | |
|---|---|
| **Exercise** | `ex1` |
| **Directory** | `python_module_01/ex1/` |
| **File(s)** | `ft_garden_data.py` |
| **Function / Class** | `Plant` |
| **Description** | First `Plant` class with `name`, `height`, `age` and a `show()` method |
| **Concepts** | Classes, `__init__`, attributes, methods |

</details>

<details>
<summary><b>ex2</b> — ft_plant_growth.py</summary>

| | |
|---|---|
| **Exercise** | `ex2` |
| **Directory** | `python_module_01/ex2/` |
| **File(s)** | `ft_plant_growth.py` |
| **Function / Class** | `Plant` |
| **Description** | `grow()` (+0.8cm) and `age()` (+1 day) methods simulating one week of growth |
| **Concepts** | Changing an object's state through methods, `round()` |

</details>

<details>
<summary><b>ex3</b> — ft_plant_factory.py</summary>

| | |
|---|---|
| **Exercise** | `ex3` |
| **Directory** | `python_module_01/ex3/` |
| **File(s)** | `ft_plant_factory.py` |
| **Function / Class** | `Plant` |
| **Description** | Creates several `Plant` instances and displays each one |
| **Concepts** | Multiple instances of the same class |

</details>

<details>
<summary><b>ex4</b> — ft_garden_security.py</summary>

| | |
|---|---|
| **Exercise** | `ex4` |
| **Directory** | `python_module_01/ex4/` |
| **File(s)** | `ft_garden_security.py` |
| **Function / Class** | `Plant` |
| **Description** | Protected attributes (`_name`, `_height`, `_age`) with getters / setters rejecting negative values |
| **Concepts** | Encapsulation, getters / setters, data validation |

</details>

<details>
<summary><b>ex5</b> — ft_plant_types.py</summary>

| | |
|---|---|
| **Exercise** | `ex5` |
| **Directory** | `python_module_01/ex5/` |
| **File(s)** | `ft_plant_types.py` |
| **Function / Class** | `Plant`, `Flower`, `Tree`, `Vegetable` |
| **Description** | Plant subclasses with their own behaviour: `bloom()`, `produce_shade()`, `grow()` / `age()` |
| **Concepts** | Inheritance, `super()`, method overriding |

</details>

<details>
<summary><b>ex6</b> — ft_garden_analytics.py</summary>

| | |
|---|---|
| **Exercise** | `ex6` |
| **Directory** | `python_module_01/ex6/` |
| **File(s)** | `ft_garden_analytics.py` |
| **Function / Class** | `Plant`, `Plant.Stats`, `Flower`, `Seed`, `Tree`, `Vegetable` |
| **Description** | Nested `Stats` class counting `grow` / `age` / `show` / `shade` calls, `Seed` inheriting from `Flower`, `check_age()` and `create_anonymous()`, `show_stats()` working on any plant |
| **Concepts** | Nested classes, `@staticmethod`, `@classmethod`, multi-level inheritance, polymorphism |

</details>

### python_module_02 — Data Engineering for Smart Agriculture

<details>
<summary><b>ex0</b> — ft_first_exception.py</summary>

| | |
|---|---|
| **Exercise** | `ex0` |
| **Directory** | `python_module_02/ex0/` |
| **File(s)** | `ft_first_exception.py` |
| **Function / Class** | `input_temperature(temp_str)`, `test_temperature(data)` |
| **Description** | Converts a string to a temperature and catches the error when the input is not a number |
| **Concepts** | `try` / `except`, `ValueError` |

</details>

<details>
<summary><b>ex1</b> — ft_raise_exception.py</summary>

| | |
|---|---|
| **Exercise** | `ex1` |
| **Directory** | `python_module_02/ex1/` |
| **File(s)** | `ft_raise_exception.py` |
| **Function / Class** | `input_temperature(temp_str)`, `test_temperature(data)` |
| **Description** | Rejects temperatures above 40°C or below 0°C by raising a `ValueError` with a custom message |
| **Concepts** | `raise`, error messages |

</details>

<details>
<summary><b>ex2</b> — ft_different_errors.py</summary>

| | |
|---|---|
| **Exercise** | `ex2` |
| **Directory** | `python_module_02/ex2/` |
| **File(s)** | `ft_different_errors.py` |
| **Function / Class** | `garden_operations(operation_number)`, `test_error_types()` |
| **Description** | Triggers then catches 4 types of errors, each one separately, then all of them in a single `except` |
| **Concepts** | `ValueError`, `ZeroDivisionError`, `FileNotFoundError`, `TypeError`, multiple `except`, catching a tuple of exceptions |

</details>

<details>
<summary><b>ex3</b> — ft_custom_errors.py</summary>

| | |
|---|---|
| **Exercise** | `ex3` |
| **Directory** | `python_module_02/ex3/` |
| **File(s)** | `ft_custom_errors.py` |
| **Function / Class** | `GardenError`, `PlantError`, `WaterError`, `check_plant()`, `check_water()` |
| **Description** | Custom exception hierarchy: `PlantError` and `WaterError` inherit from `GardenError`, so both can be caught through the parent class |
| **Concepts** | Custom exceptions, inheriting from `Exception`, `__str__` |

</details>

<details>
<summary><b>ex4</b> — ft_finally_block.py</summary>

| | |
|---|---|
| **Exercise** | `ex4` |
| **Directory** | `python_module_02/ex4/` |
| **File(s)** | `ft_finally_block.py` |
| **Function / Class** | `PlantError`, `water_plant(plant_name)`, `test_watering_system(plants)` |
| **Description** | Watering system that always closes, even when an invalid plant name raises an error |
| **Concepts** | `finally`, cleanup, `return` inside `except` |

</details>

### python_module_03 — Mastering Python Collections

<details>
<summary><b>ex0</b> — ft_command_quest.py</summary>

| | |
|---|---|
| **Exercise** | `ex0` |
| **Directory** | `python_module_03/ex0/` |
| **File(s)** | `ft_command_quest.py` |
| **Function / Class** | — |
| **Description** | Prints the program name and every command-line argument received |
| **Concepts** | `sys.argv`, `len()` |

</details>

<details>
<summary><b>ex1</b> — ft_score_analytics.py</summary>

| | |
|---|---|
| **Exercise** | `ex1` |
| **Directory** | `python_module_03/ex1/` |
| **File(s)** | `ft_score_analytics.py` |
| **Function / Class** | — |
| **Description** | Reads scores from the arguments, skips invalid ones, then prints total, average, high, low and range |
| **Concepts** | Lists, `sum()`, `max()`, `min()`, `int()` with `ValueError` |

</details>

<details>
<summary><b>ex2</b> — ft_coordinate_system.py</summary>

| | |
|---|---|
| **Exercise** | `ex2` |
| **Directory** | `python_module_03/ex2/` |
| **File(s)** | `ft_coordinate_system.py` |
| **Function / Class** | `get_player_pos()` |
| **Description** | Asks for `x,y,z` coordinates until they are valid, then computes the distance to the center and between two points |
| **Concepts** | Tuples, tuple unpacking, `str.split()`, `math.sqrt()` |

</details>

<details>
<summary><b>ex3</b> — ft_achievement_tracker.py</summary>

| | |
|---|---|
| **Exercise** | `ex3` |
| **Directory** | `python_module_03/ex3/` |
| **File(s)** | `ft_achievement_tracker.py` |
| **Function / Class** | `gen_player_achievements()` |
| **Description** | Gives random achievements to 4 players, then prints all distinct ones, the common ones, the ones unique to each player and the ones each player is missing |
| **Concepts** | Sets, `union()`, `intersection()`, `difference()`, `random.sample()` |

</details>

<details>
<summary><b>ex4</b> — ft_inventory_system.py</summary>

| | |
|---|---|
| **Exercise** | `ex4` |
| **Directory** | `python_module_03/ex4/` |
| **File(s)** | `ft_inventory_system.py` |
| **Function / Class** | `create_inventory()` |
| **Description** | Builds an inventory from `item:quantity` arguments, rejects invalid or duplicate items, then prints the share of each item and the most and least abundant ones |
| **Concepts** | Dictionaries, `dict.update()`, `dict.keys()`, `dict.values()` |

</details>

<details>
<summary><b>ex5</b> — ft_data_stream.py</summary>

| | |
|---|---|
| **Exercise** | `ex5` |
| **Directory** | `python_module_03/ex5/` |
| **File(s)** | `ft_data_stream.py` |
| **Function / Class** | `gen_event()`, `consume_event(events)` |
| **Description** | Infinite generator of random `(player, action)` events: prints 1000 of them, builds a list of 10, then consumes that list in random order until it is empty |
| **Concepts** | Generators, `yield`, `next()`, `typing.Generator`, `random.choice()`, `list.pop()` |

</details>

<details>
<summary><b>ex6</b> — ft_data_alchemist.py</summary>

| | |
|---|---|
| **Exercise** | `ex6` |
| **Directory** | `python_module_03/ex6/` |
| **File(s)** | `ft_data_alchemist.py` |
| **Function / Class** | — |
| **Description** | Capitalizes a list of player names, keeps only the ones already capitalized, gives each player a random score, then keeps the scores above the average |
| **Concepts** | List comprehensions, dict comprehensions, filtering with `if`, `str.capitalize()`, `str.isupper()`, `dict.items()` |

</details>

### python_module_04 — Digital Preservation in the Cyber Archives

<details>
<summary><b>ex0</b> — ft_ancient_text.py</summary>

| | |
|---|---|
| **Exercise** | `ex0` |
| **Directory** | `python_module_04/ex0/` |
| **File(s)** | `ft_ancient_text.py` |
| **Function / Class** | — |
| **Description** | Opens the file given as argument, prints its content, then closes it; prints an error if the file cannot be opened |
| **Concepts** | `open()`, `read()`, `close()`, `typing.IO`, `FileNotFoundError`, `PermissionError`, `IsADirectoryError` |

</details>

<details>
<summary><b>ex1</b> — ft_archive_creation.py</summary>

| | |
|---|---|
| **Exercise** | `ex1` |
| **Directory** | `python_module_04/ex1/` |
| **File(s)** | `ft_archive_creation.py` |
| **Function / Class** | — |
| **Description** | Reads a file, adds a `#` at the end of every line, then saves the result in a new file whose name is asked to the user |
| **Concepts** | `str.splitlines()`, `open(..., 'w')`, `write()` |

</details>

<details>
<summary><b>ex2</b> — ft_stream_management.py</summary>

| | |
|---|---|
| **Exercise** | `ex2` |
| **Directory** | `python_module_04/ex2/` |
| **File(s)** | `ft_stream_management.py` |
| **Function / Class** | — |
| **Description** | Same as ex1, but reads the file name from `sys.stdin`, and sends usage and error messages to `sys.stderr` (including when the new file cannot be written) |
| **Concepts** | `sys.stdin`, `sys.stdout`, `sys.stderr`, `print(..., file=...)`, `flush()` |

</details>

<details>
<summary><b>ex3</b> — ft_vault_security.py</summary>

| | |
|---|---|
| **Exercise** | `ex3` |
| **Directory** | `python_module_04/ex3/` |
| **File(s)** | `ft_vault_security.py` |
| **Function / Class** | `secure_archive(file_name, action, content)` |
| **Description** | Reads (`r`) or writes (`w`) a file safely and returns a `(success, content or error message)` tuple instead of crashing |
| **Concepts** | `with` statement (context manager), `OSError`, default arguments, returning a tuple |

</details>

### python_module_05bis — Packages, Environments and the Alchemist’s Toolchain

<details>
<summary><b>ex0</b> — construct.py / loading.py</summary>

| | |
|---|---|
| **Exercise** | `ex0` |
| **Directory** | `python_module_05bis/ex0/` |
| **File(s)** | `construct.py`<br>`loading.py`<br>`requirements.txt`<br>`pyproject.toml` |
| **Function / Class** | `in_venv()` |
| **Description** | `construct.py` tells whether it runs inside a virtual environment and shows where packages are installed. `loading.py` checks that `pandas` and `numpy` are installed, prints their versions, and explains how to install them with pip or Poetry |
| **Concepts** | Virtual environments (`venv`), `sys.prefix` / `sys.base_prefix`, `site.getsitepackages()`, `importlib.import_module()`, `importlib.metadata.version()`, `requirements.txt`, Poetry and `pyproject.toml` |

</details>

<details>
<summary><b>ex1</b> — oracle.py</summary>

| | |
|---|---|
| **Exercise** | `ex1` |
| **Directory** | `python_module_05bis/ex1/` |
| **File(s)** | `oracle.py`<br>`requirements.txt`<br>`.env.example`<br>`.gitignore` |
| **Function / Class** | `load_shell_vars()`, `load_env()`, `load_defaults()`, `check_hardcoded()`, `check_gitignore()`, `check_overrides()`, `main()` |
| **Description** | Loads the configuration (`MATRIX_MODE`, `DATABASE_URL`, `API_KEY`, `LOG_LEVEL`, `ZION_ENDPOINT`) by priority: shell variables, then `.env`, then default values. Shows every value in `development` mode and only a summary otherwise, then runs security checks: no secret hardcoded in the source, `.env` ignored by git, shell overrides applied |
| **Concepts** | Environment variables, `os.environ` / `os.getenv()`, `python-dotenv` (`load_dotenv()`), `.env` / `.env.example`, `.gitignore`, `dict.setdefault()`, `all()` / `any()` |

</details>

<details>
<summary><b>Alembic</b> — ft_alembic_0.py / ft_alembic_1.py</summary>

| | |
|---|---|
| **Exercise** | `ft_alembic_0`, `ft_alembic_1` |
| **Directory** | `python_module_05bis/` |
| **File(s)** | `ft_alembic_0.py`<br>`ft_alembic_1.py`<br>`elements.py`<br>`alchemy/__init__.py`<br>`alchemy/elements.py` |
| **Function / Class** | `create_fire()`, `create_water()`, `create_earth()`, `create_air()` |
| **Description** | `ft_alembic_0` imports a plain module (`elements.py`). `ft_alembic_1` imports the `alchemy` package: only `create_air()` is exposed by `__init__.py`, so calling `alchemy.create_earth()` raises an `AttributeError` |
| **Concepts** | Modules vs packages, `import`, `__init__.py`, `__all__`, what a package exposes |

</details>

<details>
<summary><b>Distillation</b> — ft_distillation_0.py</summary>

| | |
|---|---|
| **Exercise** | `ft_distillation_0` |
| **Directory** | `python_module_05bis/` |
| **File(s)** | `ft_distillation_0.py`<br>`alchemy/potions.py` |
| **Function / Class** | `healing_potion()`, `strength_potion()` |
| **Description** | Imports a submodule directly (`from alchemy import potions`) and brews potions mixing elements from the package and from the root `elements.py` |
| **Concepts** | `from package import module`, accessing a submodule, importing from several places |

</details>

<details>
<summary><b>Transmutation</b> — ft_transmutation_0.py</summary>

| | |
|---|---|
| **Exercise** | `ft_transmutation_0` |
| **Directory** | `python_module_05bis/` |
| **File(s)** | `ft_transmutation_0.py`<br>`alchemy/transmutation/__init__.py`<br>`alchemy/transmutation/recipes.py` |
| **Function / Class** | `lead_to_gold()` |
| **Description** | Uses a nested subpackage through its full path (`alchemy.transmutation.recipes`); `recipes.py` mixes a relative import (`from .. import elements`) and an absolute one (`from alchemy import potions`) |
| **Concepts** | Subpackages, dotted import paths, relative imports (`.` / `..`) vs absolute imports |

</details>

<details>
<summary><b>Kaboom</b> — ft_kaboom_0.py / ft_kaboom_1.py</summary>

| | |
|---|---|
| **Exercise** | `ft_kaboom_0`, `ft_kaboom_1` |
| **Directory** | `python_module_05bis/` |
| **File(s)** | `ft_kaboom_0.py`<br>`ft_kaboom_1.py`<br>`alchemy/grimoire/light_spellbook.py`<br>`alchemy/grimoire/light_validator.py`<br>`alchemy/grimoire/dark_spellbook.py`<br>`alchemy/grimoire/dark_validator.py` |
| **Function / Class** | `light_spell_record()`, `dark_spell_record()`, `validate_ingredients()` |
| **Description** | Two spellbooks that depend on their validator, which depends back on the spellbook. The light side imports the module (`from . import ...`) so the cycle works; the dark side imports a name (`from .dark_spellbook import ...`) from a partially initialized module, so `ft_kaboom_1` crashes with an `ImportError` |
| **Concepts** | Circular imports, partially initialized modules, `import module` vs `from module import name`, local imports inside a function |

</details>

## Resources

- [pyvision](https://www.github.com/ebayle42/pyvision/) by [ebayle42](https://www.github.com/ebayle42)
- [GeeksForGeeks (Functions)](https://www.geeksforgeeks.org/python/python-functions/)
- [GeeksForGeeks (Recursion)](https://www.geeksforgeeks.org/python/recursion-in-python/)
- [W3Schools (function range())](https://www.w3schools.com/python/ref_func_range.asp)
- [RealPython (if __name__ == "__main__")](https://realpython.com/if-name-main-python/)
- [IONOS (Class Python)](https://www.ionos.fr/digitalguide/sites-internet/developpement-web/classes-python/)
- [Docstring (Inheritance)](https://www.docstring.fr/glossaire/heritage/)
- [GeeksForGeeks (Static method)](https://www.geeksforgeeks.org/python/python-staticmethod/)
- [GeeksForGeeks (Class method)](https://www.geeksforgeeks.org/python/classmethod-in-python/)
- [GeeksForGeeks (str to int)](https://www.geeksforgeeks.org/python/convert-string-to-integer-in-python/)
- [W3Schools (ValueError)](https://www.w3schools.com/python/ref_exception_valueerror.asp)
- [GeeksforGeeks (Custom Errors)](https://www.geeksforgeeks.org/python/define-custom-exceptions-in-python/) 
- [Educative (__str__ method)](https://www.educative.io/answerswhat-is-the-str-method-in-python)
- [GeeksForGeeks (sys-argv)](https://www.geeksforgeeks.org/python/how-to-use-sys-argv-in-python/)
- [GeeksForGeeks (Python lists)](https://www.geeksforgeeks.org/python/python-lists/)
- [GeeksForGeeks (sum())](https://www.geeksforgeeks.org/python/sum-function-python/)
- [GeeksForGeeks (max())](https://www.geeksforgeeks.org/python/python-max-function/)
- [GeeksForGeeks (min())](https://www.geeksforgeeks.org/python/python-min-function/)
- [GeeksForGeeks (set())](https://www.geeksforgeeks.org/python/sets-in-python/)
- [GeeksForGeeks (random())](https://www.geeksforgeeks.org/python/random-numbers-in-python/)
- [GeeksForGeeks (Union, Intersection, Difference)](https://www.geeksforgeeks.org/python/python-set-operations-union-intersection-difference-symmetric-difference/)
- [GeeksForGeeks (Dictionnary)](https://www.geeksforgeeks.org/python/python-dictionary/)
- [W3Schools (dict.update())](https://www.w3schools.com/python/ref_dictionary_update.asp)
- [W3Schools (dict.keys())](https://www.w3schools.com/python/ref_dictionary_keys.asp)
- [W3Schools (dict.values())](https://www.w3schools.com/python/ref_dictionary_values.asp)
- [GeeksForGeeks (list())](https://www.geeksforgeeks.org/python/python-lists/)
- [GeeksForGeeks (yield)](https://www.geeksforgeeks.org/python/python-yield-keyword/)
- [W3Schools (open())](https://www.w3schools.com/python/ref_func_open.asp)
- [TutorialPoint (close())](https://www.tutorialspoint.com/python/file_close.htm)
- [GeeksforGeeks (write())](https://www.geeksforgeeks.org/python/writing-to-file-in-python/)
- [GeeksforGeeks (with statement)](https://www.geeksforgeeks.org/python/with-statement-in-python/)
- [GeeksforGeeks Virtual Environnement](https://www.geeksforgeeks.org/python/determining-if-python-is-running-in-a-virtualenv/)
- [GeeksforGeeks External modules](https://www.geeksforgeeks.org/python/external-modules-in-python/)
- [GeeksforGeeks Requirement file](https://www.geeksforgeeks.org/python/how-to-create-requirements-txt-file-in-python/)
- [GeeksforGeeks Importlib](https://www.geeksforgeeks.org/python/importlib-package-in-python/)
- [Csatlas Import own file in Python](https://csatlas.com/python-import-file-module/)
- [PyPI (python-dotenv)](https://pypi.org/project/python-dotenv/)
- [Python docs (Packages)](https://docs.python.org/3/tutorial/modules.html#packages)
- [Python docs (Intra-package references)](https://docs.python.org/3/tutorial/modules.html#intra-package-references)
- [RealPython (Absolute vs Relative imports)](https://realpython.com/absolute-vs-relative-python-imports/)