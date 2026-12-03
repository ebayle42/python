import sys
import typing

if __name__ == "__main__":
    if len(sys.argv) != 2:
        print("Usage: ft_ancient_text.py <file>", file=sys.stderr)
    else:
        print("=== Cyber Archives Recovery & Preservation ===")
        try:
            print(f"Accessing file '{sys.argv[1]}'")
            print("---\n")
            f: typing.IO = open(sys.argv[1], 'r')
            content = f.read()
            f.close()
            print(content)
            print("---")
            print(f"File '{sys.argv[1]}' closed.\n")

            print("Transform data:")
            print("---\n")
            lines = content.splitlines()
            new_content = ""
            for line in lines:
                new_content += line + "#\n"
            print(new_content)
            print("---")

            sys.stdout.write("Enter new file name (or empty): ")
            sys.stdout.flush()
            name = sys.stdin.readline()
            if name and name[-1] == "\n":
                name = name[:-1]

            if name:
                print(f"Saving data to '{name}'")
                try:
                    g: typing.IO = open(name, 'w')
                    g.write(new_content)
                    g.close()
                    print(f"Data saved in file '{name}'.")
                except (PermissionError, IsADirectoryError,
                        FileNotFoundError) as error:
                    print(f"[STDERR] Error opening file '{name}': {error}",
                          file=sys.stderr)
                    print("Data not saved.")
            else:
                print("Not saving data.")
        except (FileNotFoundError, PermissionError,
                IsADirectoryError) as error:
            print(f"[STDERR] Error opening file '{sys.argv[1]}': {error}",
                  file=sys.stderr)
