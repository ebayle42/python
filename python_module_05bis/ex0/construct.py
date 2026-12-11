import sys
import os
import site


def in_venv() -> bool:
    return sys.prefix != sys.base_prefix


if __name__ == "__main__":
    if in_venv():
        print("LABORATORY STATUS: The laboratory is sealed\n")
        print(f"Current Python {sys.executable}")
        print(f"Virtual Environement: {os.path.basename(sys.prefix)}")
        print(f"Environement path {sys.prefix}\n")
        print("SUCCESS: You are working in an isolated environment!")
        print("Safe to install reagents without affecting")
        print("the global system.")
        print("Reagent installation path:")
        for path in site.getsitepackages():
            print(path)
    else:
        print("LABORATORY STATUS: You are working in the open\n")
        print(f"Current Python {sys.executable}")
        print("Virtual Environement: None detected\n")
        print("WARNING: You are in the global environment!")
        print("Every reagent you install here leaks into the whole system.\n")
        print("To seal the laboratory, run:")
        print("python3 -m venv lab_venv")
        print("source lab_env/bin/activate # On Unix")
        print("lab_env\\Scripts\\activate # On Windows\n")
        print("Then run this program again.")
