import random
import re
from typing import List, Union

ELEMENTS = [
    ("B", "Bread"),
    ("M", "Meat"),
    ("C", "Cheese")
]

TUPLE_NAMES = [
    "zero",
    "single",
    "Double",
    "Triple",
    "Quadruple",
    "Quintuple",
    "Sextuple",
    "Septuple",
    "Octuple",
    "Nonuple",
]


def ntuple(n: int) -> str:
    if n < 2:
        return ""
    if n > 6:
        return f"{n}-tuple"
    return TUPLE_NAMES[n]


def resolve_sn(s: Union[str, List], delim: str = " ") -> str:
    if isinstance(s, str):
        return s
    return delim.join(x for x in s if x)


def sn(stack: str) -> str:
    return resolve_sn(_sn(stack))


def _element_name(code: str) -> str:
    for c, name in ELEMENTS:
        if c == code:
            return name
    raise ValueError(f"unknown stack code: {code!r}")


def _sn(stack: str) -> Union[str, List]:
    if len(stack) == 0:
        return []
    if len(stack) == 1:
        return _element_name(stack)
    if stack == "BB":
        return ["Nothing Burger"]
    if re.match(r"^B(M+)B$", stack):
        tuple_n = len(stack) - 2
        return [ntuple(tuple_n), "Hamburger"]
    if re.match(r"^B((?:MC|CM)+)B$", stack):
        tuple_n = (len(stack) - 2) // 2
        return [ntuple(tuple_n), "Cheeseburger"]
    repeat_match = re.match(r"^(.+?)\1+$", stack)
    if repeat_match:
        inner = repeat_match.group(1)
        tuple_n = len(stack) // len(inner)
        return [ntuple(tuple_n), sn(inner)]
    decker_match = re.match(r"^(B(.+?))\1+B$", stack)
    if decker_match:
        inner = decker_match.group(2)
        tuple_n = (len(stack) - 1) // (len(inner) + 1)
        return [ntuple(tuple_n), "Decker", sn(inner), "Sandwich"]
    sandwich_match = re.match(r"^B(.*)B$", stack)
    if sandwich_match:
        contents = sandwich_match.group(1)
        return [sn(contents), "Sandwich"]
    whatever_match = re.match(r"^([^B]*?)B([^B]*?)B(.*)$", stack)
    if whatever_match:
        bot = whatever_match.group(1)
        sw = whatever_match.group(2)
        top = whatever_match.group(3)
        return [
            resolve_sn(
                [sn(top), sn(f"B{sw}B"), sn(bot)],
                " on ",
            )
        ]
    last = stack[-1]
    rest = stack[:-1]
    return [sn(last), "on", sn(rest)]


def sammy_name(stack: str) -> str:
    return sn(stack.replace("T", "B"))

def random_burger():
    return ''.join(random.choice(ELEMENTS)[0] for _ in range(random.randint(12, 20)))

if __name__ == "__main__":
    cases = [
        "BMB",
        "BMMB",
        "BB",
        "BBMBBMBB",
        "BBMMBB",
        "BCMB",
        "BMCB",
        "BMCMCB",
        "BMCCMB",
        "BCMCB",
        "BBBB",
        "BMBMB",
        "BMMMBMMMB",
        "BMBMBMBMB",
        "BCMBCMBCMB",
        "BCMCCBCMCBC",
        "BBBBBBBBBBBBBBBBB",
        "BMMMMBMMMMBMMBMBMBMMBM",
        "MMMM",
        "MCMBCBCMB",
    ]
    for s in cases:
        print(f"{s} => {resolve_sn(_sn(s))}")
