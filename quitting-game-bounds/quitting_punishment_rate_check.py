"""Verify both signed two-player punishment examples with rational arithmetic."""

from fractions import Fraction


def check_examples(menu_count: int) -> None:
    for sign in (-1, 1):
        value = Fraction(0)
        for count in range(1, menu_count + 1):
            hazard = (1 - sign * value) / (3 - sign * value)
            quit_value = sign * (1 - 2 * hazard)
            continue_value = value + hazard * (sign - value)
            assert 0 < hazard < 1
            assert quit_value == continue_value

            # At an intersection of oppositely sloped affine branches,
            # the maximum has its minimum at that intersection.
            assert (-2 * sign) * (sign - value) < 0
            value = max(quit_value, continue_value)
            assert value == sign * (1 - Fraction(2, count + 2))

        print(f"Verified {menu_count} exact menu iterates for sign {sign:+}.")


if __name__ == "__main__":
    check_examples(200)
