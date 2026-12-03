"""Check the Post correspondence encoding and the fixed binary input alphabet."""

from itertools import product


TILES = (("1", "12"), ("21", "1"), ("2", "22"))
CODES = dict(zip(("00", "01", "10"), TILES))


def ternary(text):
    return int(text, 3) if text else 0


def tile_matrix(tile):
    top, bottom = tile
    return (
        (3 ** len(top), 0, 0),
        (0, 3 ** len(bottom), 0),
        (ternary(top), ternary(bottom), 1),
    )


def multiply(row, matrix):
    return tuple(sum(x * y for x, y in zip(row, column)) for column in zip(*matrix))


def check_tile_words():
    matrices = tuple(tile_matrix(tile) for tile in TILES)
    checked = 0
    for length in range(1, 8):
        for indices in product(range(len(TILES)), repeat=length):
            row = (0, 0, 1)
            for index in indices:
                row = multiply(row, matrices[index])
            top, bottom = (
                "".join(TILES[index][side] for index in indices) for side in (0, 1)
            )
            assert row == (ternary(top), ternary(bottom), 1)
            assert (row[0] == row[1]) == (top == bottom)
            checked += 1
    assert TILES[0][0] + TILES[1][0] == TILES[0][1] + TILES[1][1]
    assert checked == 3279
    print(f"Verified exact affine encoding on {checked:,} nonempty tile words.")


def read_binary(word):
    matrices = {code: tile_matrix(tile) for code, tile in CODES.items()}
    prefixes = {code[:length] for code in CODES for length in range(len(code))}
    rows = {"": (0, 0, 1)}
    indicator_prefix = ""
    completed_tile = False
    for bit in word:
        next_rows = {}
        for prefix, row in rows.items():
            extended = prefix + bit
            if extended in prefixes:
                next_rows[extended] = row
            elif extended in matrices:
                next_rows[""] = multiply(row, matrices[extended])
        rows = next_rows

        if indicator_prefix is not None:
            extended = indicator_prefix + bit
            if extended in prefixes:
                indicator_prefix = extended
            elif extended in CODES:
                indicator_prefix = ""
                completed_tile = True
            else:
                indicator_prefix = None

    top, bottom, _ = rows.get("", (0, 0, 0))
    malformed_or_empty = indicator_prefix != "" or not completed_tile
    return top - bottom + int(malformed_or_empty)


def check_binary_words():
    checked = 0
    for length in range(13):
        for bits in product("01", repeat=length):
            word = "".join(bits)
            chunks = [word[i:i + 2] for i in range(0, length, 2)]
            if not chunks or any(chunk not in CODES for chunk in chunks):
                assert read_binary(word) == 1
            else:
                top, bottom = (
                    "".join(CODES[chunk][side] for chunk in chunks) for side in (0, 1)
                )
                assert (read_binary(word) == 0) == (top == bottom)
            checked += 1
    assert checked == 8191
    print(f"Verified the binary buffer on all {checked:,} bit strings through length 12.")


if __name__ == "__main__":
    check_tile_words()
    check_binary_words()
