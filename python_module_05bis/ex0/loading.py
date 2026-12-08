#!/usr/bin/env python3
from importlib import import_module, metadata

module_dict: dict[str, str] = {
    "pandas": "Data manipulation ready",
    "numpy": "Numerical computation ready"
}

if __name__ == "__main__":
    miss: int = 0
    print("\nREAGENT STATUS: Loading reagents...\n")
    print("Checking dependencies:")
    for module, description in module_dict.items():
        try:
            import_module(module)
            version: str = metadata.version(module)
            print(f"[OK] {module} ({version}) - {description}")
        except ImportError as error:
            print(f"[KO]: {error}")
            miss += 1
    if miss == 0:
        print("pip vs Poetry:")
        print("  requirements.txt declares what to install; "
                    "pip resolves it at install time.")
        print("  pyproject.toml declares the same constraints, and Poetry "
                    "pins the resolved")
        print("  versions in poetry.lock so every install is identical.\n")
        print("All reagents present and accounted for.")
    else: 
        print("Install dependencies with pip: ")
        print("- pip install -r ex0/requirements.txt")
        print("- python3 ex0/loading.py")
        print()
        print("Install dependencies with Poetry: ")
        print("- cd ex0 && poetry install")
        print("- poetry run python loading.py")