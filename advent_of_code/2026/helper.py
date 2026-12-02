from hashlib import md5
from sys import maxsize
from glob import glob
from os import path as _path
from math import sqrt
from typing import List, Tuple
import pathlib

BLOCK_CHARACTER = "█"
__year__ = str(pathlib.Path(__file__).parent.resolve()).split("/")[-1]
paths = [f"advent_of_code/{__year__}/input.txt", f"{__year__}/input.txt", "input.txt"]
for path in paths:
    if _path.exists(path):
        with open(path, "r") as f:
            problem_data = f.read().strip()
        with open(path, "r") as f:
            unsanitized_problem_data = f.read()


def remove_last(l: list, element, n: int = 1):
    """Removes the n last elements from a list inplace

    Args:
        l (list): The input list to be modified in place
        element (_type_): The given element to be removed from the list n times if present else the list remains untouched
        n (int, optional): The number of times to remove the element from the back. Defaults to 1.
    """
    __remove_internal(l, element, n, False)


def remove_first(l: list, element, n: int = 1):
    """Removes the n first elements from a list inplace

    Args:
        l (list): The input list to be modified in place
        element (_type_): The given element to be removed from the list n times if present else the list remains untouched
        n (int, optional): The number of times to remove the element from the front. Defaults to 1.
    """
    __remove_internal(l, element, n, True)


def __remove_internal(l: list, element, n: int, from_zero: bool):
    n = max(1, n)
    length = len(l)
    args = (length - 1, -1, -1) if not from_zero else (0, length, 1)
    for idx in range(*args):
        if l[idx] == element:
            l.pop(idx)
            n -= 1
            if n == 0:
                return


def pprint_sparse_grid(grid: dict, clamp_range: int = 250):
    """Pretty print a section or all of a sparse grid like structure

    Args:
        grid (dict): Mapping between coordinate tuple and some string or character at each position, non-listed positions are assumed to be off/empty
    """
    xs = [maxsize, -maxsize]
    ys = [maxsize, -maxsize]
    for data_point in grid:
        x, y = data_point
        xs[0] = min(xs[0], x)
        ys[0] = min(ys[0], y)
        xs[1] = max(xs[1], x)
        ys[1] = max(ys[1], y)
    if clamp_range:
        if xs[1] - xs[0] > clamp_range:
            xs[1] = xs[0] + clamp_range
        if ys[1] - ys[0] > clamp_range:
            ys[1] = ys[0] + clamp_range
    print(
        " " * 4 + "".join([str(i)[-1] if i != 0 else "_" for i in range(xs[0], xs[1])])
    )
    for y in range(ys[0], ys[1] + 1):
        prefix = (
            str(y).zfill(4) if y < 0 else ("+" + str(y).zfill(3) if y > 0 else "   |")
        )
        print(prefix + " ", end="")
        for x in range(xs[0], xs[1] + 1):
            print(str(grid[(x, y)])[0] if (x, y) in grid else " ", end="")
        print()


def unrestricted_neighbors_2D(x: int, y: int, use_diagonals: bool):
    return get_neighbors_2D(x, y, use_diagonals, maxsize, maxsize, -maxsize, -maxsize)


def get_neighbors_2D(
    x: int,
    y: int,
    use_diagonals: bool,
    exclusive_ub_x: int,
    exclusive_ub_y: int,
    inclusive_lb_x: int = 0,
    inclusive_lb_y: int = 0,
) -> List[Tuple[int, int]]:
    """Returns the coordinates of the neighbors for a given (x, y) coordinate pair in 2-dimensional space

    Args:
        x (int): The x-coordinate, in a coordinate-system where left is negative and right is positive
        y (int): The y-coordinate, in a coordinate-system where down is negative and up is positive
        use_diagonals (bool): Indicates whether to return TL, TR, BL, BR neighbors too
        exclusive_ub_x (int): The upper x-limit of the grid (such as len(grid[0]))
        exclusive_ub_y (int): The upper y-limit of the grid (such as len(grid))
        inclusive_lb_x (int, optional): The lower x-limit of the grid. Defaults to 0.
        inclusive_lb_y (int, optional): The lower y-limit of the grid. Defaults to 0.

    Returns:
        List[Tuple[int, int]]: List of (x, y) tuples that identify the valid neighbors.
    """
    neighbors = []
    if y > inclusive_lb_y:
        # top
        neighbors.append((x, y - 1))
        if x > inclusive_lb_x and use_diagonals:
            # top left
            neighbors.append((x - 1, y - 1))
        if x < exclusive_ub_x - 1 and use_diagonals:
            # top right
            neighbors.append((x + 1, y - 1))
    if y < exclusive_ub_y - 1:
        # bottom
        neighbors.append((x, y + 1))
        if x > inclusive_lb_x and use_diagonals:
            # bottom left
            neighbors.append((x - 1, y + 1))
        if x < exclusive_ub_x - 1 and use_diagonals:
            # bottom right
            neighbors.append((x + 1, y + 1))
    if x > inclusive_lb_x:
        # left
        neighbors.append((x - 1, y))
    if x < exclusive_ub_x - 1:
        # right
        neighbors.append((x + 1, y))
    return neighbors


def flip_square_string_90_degrees_right(string: str):
    """Rotates the input string clockwise

    Args:
        string (str): The input matrix separated by newlines

    Returns:
        str: The matrix rotated by 3 hours clockwise
    """
    assert sqrt(len(string.replace("\n", ""))).is_integer()
    columns = string.splitlines()[::-1]
    output = ""
    for index in range(len(columns)):
        output += "".join([col[index] for col in columns]) + "\n"
    output = output.strip("\n")
    return output


def flip_square_string_180_degrees_along_horizontal_axis(string: str):
    """Switch up and down with eachother in a string that is in rectangle form, separated by newlines

    Args:
        string (str): The input matrix separated by newlines

    Returns:
        str: The flipped matrix
    """
    assert sqrt(len(string.replace("\n", ""))).is_integer()
    rows = string.splitlines()[::-1]
    return "\n".join(rows)


def flip_square_string_180_degrees_along_vertical_axis(string: str):
    """Switch left and right with eachother in a string that is in rectangle form, separated by newlines

    Args:
        string (str): The input matrix separated by newlines

    Returns:
        str: The flipped matrix
    """
    assert sqrt(len(string.replace("\n", ""))).is_integer()
    output = []
    for row in string.splitlines():
        output.append([c for c in row])
        for col_idx in range(len(row) // 2):
            output[-1][col_idx], output[-1][-col_idx - 1] = (
                row[-col_idx - 1],
                row[col_idx],
            )
        output[-1] = "".join(output[-1])
    return "\n".join(output)


UP = (0, 1)
UP_flip = (0, -1)
DOWN = (0, -1)
DOWN_flip = (0, 1)
RIGHT = (1, 0)
LEFT = (-1, 0)
TL = (-1, 1)
BL = (-1, -1)
TR = (1, 1)
BR = (1, -1)


def is_integer_negative_support(string) -> bool:
    try:
        if string[0] == "-" or string[0] == "+":
            return (string[1:]).isnumeric()
        return string.isnumeric()
    except:
        return False


class DIR:
    def __init__(self, should_flip_up_down):
        self.up = (0, 1) if not should_flip_up_down else (0, -1)
        self.down = (0, -1) if not should_flip_up_down else (0, 1)
        self.right = (1, 0)
        self.left = (-1, 0)
        self.top_left = (-1, 1) if not should_flip_up_down else (-1, -1)
        self.bottom_left = (-1, -1) if not should_flip_up_down else (-1, 1)
        self.top_right = (1, 1) if not should_flip_up_down else (1, -1)
        self.bottom_right = (1, -1) if not should_flip_up_down else (1, 1)

    def apply_transformation(self, relative_to, transformation):
        """Transforms the given direction in relative_to by the transformation direction.
        Be aware that diagonal relative_to directions transformed by a diagonal transformation might be wrong.

        Args:
            relative_to (tuple): The direction you want to transform relative to
            transformation (tuple): The transformation direction to be applied

        Returns:
            tuple: The transformed direction
        """
        match transformation:
            case self.up:
                return relative_to
            case self.down:
                match relative_to:
                    case self.up:
                        return self.down
                    case self.down:
                        return self.up
                    case self.left:
                        return self.right
                    case self.right:
                        return self.left
                    case self.top_left:
                        return self.bottom_right
                    case self.top_right:
                        return self.bottom_left
                    case self.bottom_left:
                        return self.top_right
                    case self.bottom_right:
                        return self.top_left
            case self.left:
                match relative_to:
                    case self.up:
                        return self.left
                    case self.down:
                        return self.right
                    case self.left:
                        return self.down
                    case self.right:
                        return self.up
                    case self.top_left:
                        return self.bottom_left
                    case self.top_right:
                        return self.top_left
                    case self.bottom_left:
                        return self.bottom_right
                    case self.bottom_right:
                        return self.top_right
            case self.right:
                match relative_to:
                    case self.up:
                        return self.right
                    case self.down:
                        return self.left
                    case self.left:
                        return self.up
                    case self.right:
                        return self.down
                    case self.top_left:
                        return self.top_right
                    case self.top_right:
                        return self.bottom_right
                    case self.bottom_left:
                        return self.top_left
                    case self.bottom_right:
                        return self.bottom_left
            case self.top_left:
                match relative_to:
                    case self.up:
                        return self.top_left
                    case self.down:
                        return self.bottom_right
                    case self.left:
                        return self.bottom_left
                    case self.right:
                        return self.top_right
                    case self.top_left:
                        return self.left
                    case self.top_right:
                        return self.up
                    case self.bottom_left:
                        return self.down
                    case self.bottom_right:
                        return self.right
            case self.top_right:
                match relative_to:
                    case self.up:
                        return self.top_right
                    case self.down:
                        return self.bottom_left
                    case self.left:
                        return self.top_left
                    case self.right:
                        return self.bottom_right
                    case self.top_left:
                        return self.up
                    case self.top_right:
                        return self.right
                    case self.bottom_left:
                        return self.left
                    case self.bottom_right:
                        return self.down
            case self.bottom_left:
                match relative_to:
                    case self.up:
                        return self.bottom_left
                    case self.down:
                        return self.top_right
                    case self.left:
                        return self.bottom_right
                    case self.right:
                        return self.top_left
                    case self.top_left:
                        return self.right
                    case self.top_right:
                        return self.down
                    case self.bottom_left:
                        return self.up
                    case self.bottom_right:
                        return self.left
            case self.bottom_right:
                match relative_to:
                    case self.up:
                        return self.bottom_right
                    case self.down:
                        return self.top_left
                    case self.left:
                        return self.top_right
                    case self.right:
                        return self.bottom_left
                    case self.top_left:
                        return self.down
                    case self.top_right:
                        return self.left
                    case self.bottom_left:
                        return self.right
                    case self.bottom_right:
                        return self.up


transform = DIR(False).apply_transformation
transform_flip = DIR(True).apply_transformation


def throw(msg: str = "Unreachable code detected"):
    raise Exception(msg)


def get_md5_hash(s: str):
    return md5(s.encode()).hexdigest()


def count(input_data: str) -> dict:
    d = {}
    for char in input_data:
        if char not in d:
            d[char] = 0
        d[char] += 1
    return d
