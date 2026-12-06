#!/usr/bin/env python3
"""Lexical input for the guard, not a Swift parser or a build-configuration oracle.

Keep line numbers and string delimiters for copy/asset advisories, mask literal contents,
and retain executable interpolations. Prefix uncertain conditional branches with '?'.
Evaluate DEBUG/INTERNAL/STAGING as false for release-oriented hygiene checks; other
conditions remain unknown and must never cause a hard block without build evidence.
"""
import re
import sys
from pathlib import Path


def conjunction(a, b):
    if a is False or b is False:
        return False
    return True if a is True and b is True else None


def negate(value):
    return None if value is None else not value


def condition(expression):
    # Calls and comparisons depend on the target/toolchain; preserve uncertainty.
    tokens = re.findall(r"&&|\|\||!|\(|\)|[A-Za-z_][A-Za-z_0-9]*|\S", expression)
    position = 0

    def atom():
        nonlocal position
        if position >= len(tokens):
            raise ValueError
        token = tokens[position]
        position += 1
        if token == "!":
            return negate(atom())
        if token == "(":
            result = disjunction()
            if position >= len(tokens) or tokens[position] != ")":
                raise ValueError
            position += 1
            return result
        if token in {"DEBUG", "INTERNAL", "STAGING", "false"}:
            return False
        if token == "true":
            return True
        if not re.fullmatch(r"[A-Za-z_][A-Za-z_0-9]*", token):
            raise ValueError
        return None

    def both():
        nonlocal position
        value = atom()
        while position < len(tokens) and tokens[position] == "&&":
            position += 1
            value = conjunction(value, atom())
        return value

    def disjunction():
        nonlocal position
        value = both()
        while position < len(tokens) and tokens[position] == "||":
            position += 1
            value = negate(conjunction(negate(value), negate(both())))
        return value

    try:
        value = disjunction()
        return value if position == len(tokens) else None
    except ValueError:
        return None


def mask_literals(source):
    output = list(source)
    position = 0
    opener_pattern = re.compile(r'(#+)?("""|")')

    def mask(start, end, replacement=" "):
        for index in range(start, end):
            if source[index] != "\n":
                output[index] = replacement

    def string(hashes, delimiter):
        nonlocal position
        opener = hashes + delimiter
        closer = delimiter + hashes
        escape = "\\" + hashes
        interpolation = escape + "("
        position += len(opener)
        while position < len(source):
            if source.startswith(closer, position):
                position += len(closer)
                return
            if source.startswith(interpolation, position):
                mask(position, position + len(interpolation))
                position += len(interpolation)
                code(interpolated=True)
            elif source.startswith(escape, position):
                end = min(position + len(escape) + 1, len(source))
                mask(position, end, "x")
                position = end
            else:
                mask(position, position + 1, "x")
                position += 1

    def code(interpolated=False):
        nonlocal position
        depth = 1
        while position < len(source):
            if source.startswith("//", position):
                end = source.find("\n", position)
                end = len(source) if end < 0 else end
                mask(position, end)
                position = end
            elif source.startswith("/*", position):
                start = position
                position += 2
                nesting = 1
                while position < len(source) and nesting:
                    if source.startswith("/*", position):
                        nesting += 1
                        position += 2
                    elif source.startswith("*/", position):
                        nesting -= 1
                        position += 2
                    else:
                        position += 1
                mask(start, position)
            else:
                match = opener_pattern.match(source, position)
                if match:
                    string(match.group(1) or "", match.group(2))
                else:
                    character = source[position]
                    position += 1
                    if interpolated:
                        if character == "(":
                            depth += 1
                        elif character == ")":
                            depth -= 1
                            if depth == 0:
                                output[position - 1] = " "
                                return

    code()
    return "".join(output)


def source_lines(source):
    # Keep each parent's active state separately from its remaining branches.
    active = True
    stack = []
    for number, line in enumerate(mask_literals(source).splitlines(), 1):
        directive = re.match(r"^\s*#(if|elseif|else|endif)\b(.*)", line)
        if directive:
            name, expression = directive.groups()
            if name == "if":
                test = condition(expression.strip())
                stack.append([active, conjunction(active, negate(test))])
                active = conjunction(active, test)
            elif stack and name == "elseif":
                test = condition(expression.strip())
                remaining = stack[-1][1]
                stack[-1][1] = conjunction(remaining, negate(test))
                active = conjunction(remaining, test)
            elif stack and name == "else":
                active = stack[-1][1]
                stack[-1][1] = False
            elif stack and name == "endif":
                active = stack.pop()[0]
            continue
        if active is not False and line.strip():
            yield ("?" if active is None else "") + f"{number}:{line}"


if __name__ == "__main__":
    print("\n".join(source_lines(Path(sys.argv[1]).read_text())))
