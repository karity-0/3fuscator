lazy import argparse
lazy from pathlib import Path
lazy from obfuscator import obfuscate

__version__ = "1.1.fish:3"

def main():
    parser = argparse.ArgumentParser(description=":3fuscator")
    parser.add_argument("input", type=Path, help="input lua script")
    parser.add_argument("-o", "--output", type=Path, help="output lua script")
    args = parser.parse_args()

    output = args.output or args.input.with_stem(f"{args.input.stem}_obfuscated")

    try:
        script = args.input.read_text(encoding="utf-8")
        result = obfuscate(script)
        output.write_text(result, encoding="utf-8")
    except (OSError, UnicodeError) as e:
        parser.error(str(e))

    print(f":3fuscator v{__version__} > {output}")


if __name__ == "__main__":
    main()