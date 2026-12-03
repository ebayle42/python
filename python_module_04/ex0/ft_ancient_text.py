import sys
import typing

if __name__ == "__main__":
    if len(sys.argv) != 2:
        print("Usage: ft_ancient_text.py <file>\n")
    if len(sys.argv) == 2:
        print("=== Cyber Archives Recovery ===")
        try:
            print(f"Accessing file '{sys.argv[1]}'")
            print("---\n")
            f: typing.IO = open(sys.argv[1], 'r')
            content = f.read()
            f.close()
            print(f"{content}")
            print("---")
            print(f"File '{sys.argv[1]}' closed.")
        except (FileNotFoundError, PermissionError,
                IsADirectoryError) as error:
            print(f"Error opening file '{sys.argv[1]}': {error}")
