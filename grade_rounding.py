"""Round grades according to the rules of the Grading Students exercise."""

import argparse
from collections.abc import Iterable


def round_grades(grades: Iterable[int]) -> list[int]:
    """Round valid grades below the next multiple of five by one or two points.

    Grades below 38 remain unchanged. Values must be integers from 0 to 100.
    """
    result = []
    for grade in grades:
        if isinstance(grade, bool) or not isinstance(grade, int) or not 0 <= grade <= 100:
            raise ValueError("Grades must be integers from 0 to 100.")
        difference = (5 - grade % 5) % 5
        result.append(grade + difference if grade >= 38 and 0 < difference < 3 else grade)
    return result


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("grades", nargs="+", type=int, help="grades from 0 to 100")
    args = parser.parse_args()
    try:
        print(*round_grades(args.grades))
    except ValueError as error:
        parser.error(str(error))


if __name__ == "__main__":
    main()
