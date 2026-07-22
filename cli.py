import argparse
from converter import Converter
from units import UNITS

def unit_exists(unit):
    for category, units in UNITS.items():
        if isinstance(units, dict) and unit in units:
            return True
        if isinstance(units, list) and unit in units:
            return True
    return False

def find_category(unit):
    for category, units in UNITS.items():
        if isinstance(units, dict) and unit in units:
            return category
        if isinstance(units, list) and unit in units:
            return category
    return None

def main():
    parser = argparse.ArgumentParser(description="Unit Converter CLI")
    parser.add_argument(
        "value",
        type = float,
        help = "Numeric value to convert"
    )

    parser.add_argument(
        "from_unit",
        type = str,
        help = "Unit to convert from"
    )

    parser.add_argument(
        "to_unit",
        type = str,
        help = "Unit to convert to"
    )

    args = parser.parse_args()
    if args.value < 0:
        print("Error: value cannot be negative")
        return
    if not unit_exists(args.from_unit):
        print(f"Error: Invalid from_unit: {args.from_unit}")
        return
    if not unit_exists(args.to_unit):
        print(f"Error: Invalid to_unit: {args.to_unit}")
        return
    cat_from = find_category(args.from_unit)
    cat_to = find_category(args.to_unit)
    if cat_from != cat_to:
        print(f"Error: Incompatible units: {args.from_unit} and {args.to_unit}")
        return
    converter = Converter()
    result = converter.convert(args.value, args.from_unit, args.to_unit)
    print (result)

if __name__ == "__main__":
    main()