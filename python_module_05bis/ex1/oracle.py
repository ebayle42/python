import os
from dotenv import load_dotenv


PATH_FOLDER = os.path.dirname(os.path.abspath(__file__))
PATH_FILE = os.path.abspath(__file__)
PATH_ENV = os.path.join(PATH_FOLDER, ".env")
ENV: list[str] = ['MATRIX_MODE', 'DATABASE_URL', 'API_KEY', 'LOG_LEVEL',
                  'ZION_ENDPOINT']
DEFAULTS: dict[str, str] = {'MATRIX_MODE': 'development', 'LOG_LEVEL': 'INFO'}
SHELL_ENV: dict[str, str] = {k: os.environ[k] for k in ENV if k in os.environ}
SENSITIVE: list[str] = ['DATABASE_URL', 'API_KEY', 'ZION_ENDPOINT']
ARGV: dict[str, str] = {}


def check_env() -> bool:
    return os.path.exists(PATH_ENV)


def load_shell_vars() -> None:
    for key, value in SHELL_ENV.items():
        ARGV[key] = value


def load_env() -> None:
    load_dotenv(PATH_ENV)
    for key in ENV:
        if key not in ARGV:
            value = os.getenv(key)
            if value is not None:
                ARGV[key] = value


def load_defaults() -> None:
    for key, value in DEFAULTS.items():
        ARGV.setdefault(key, value)


def check_hardcoded() -> bool:
    with open(PATH_FILE, "r") as f:
        source = f.read()
    for key in SENSITIVE:
        value = ARGV.get(key)
        if value and value in source:
            return False
    return True


def check_gitignore() -> bool:
    gitignore = os.path.join(PATH_FOLDER, ".gitignore")
    if not os.path.exists(gitignore):
        return False
    with open(gitignore, "r") as f:
        return any(line.strip() == ".env" for line in f)


def check_overrides() -> bool:
    return all(ARGV.get(k) == v for k, v in SHELL_ENV.items())


def main() -> None:
    print("\nORACLE STATUS: Consulting the configuration...\n")
    load_shell_vars()
    if check_env():
        load_env()
    else:
        print("WARNING: Missing configuration, no .env found")
        print("Copy .env.example to .env, using default values\n")
    load_defaults()
    print("Configuration loaded:")
    mode = ARGV[ENV[0]]
    if mode == "development":
        for name in ENV:
            print(f"{name}: {ARGV.get(name, '(not set)')}")
    else:
        print(f"Mode: {mode}")
        if ARGV.get(ENV[1]):
            print("Database: Connected to local instance")
        else:
            print("Database: Not connected to local instance")
        if ARGV.get(ENV[2]):
            print("API Access: Authenticated")
        else:
            print("API Access: Not authenticated")
        print(f"Log Level: {ARGV[ENV[3]]}")
        if ARGV.get(ENV[4]):
            print("Remote Network: Online")
        else:
            print("Remote Network: Offline")
    print("\nConfiguration security check:")
    if check_hardcoded():
        print("[OK] No hardcoded secrets detected")
    else:
        print("[KO] Hardcoded secrets detected")
    if check_gitignore():
        print("[OK] .env file properly ignored by git")
    else:
        print("[KO] .env file not ignored by git")
    if check_overrides():
        print("[OK] Production overrides available")
    else:
        print("[KO] Production overrides not available")
    print("\nThe Oracle sees all configurations.")


if __name__ == "__main__":
    main()
