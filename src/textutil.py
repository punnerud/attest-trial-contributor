"""A contributor's own code: a few functions to be validated by somebody else's pinned workflow."""


def count_words(text):
    n, inside = 0, False
    for ch in text:
        if ch.isspace():
            inside = False
        elif not inside:
            inside = True
            n += 1
    return n


def longest_run(xs):
    best = run = 0
    for i in range(len(xs)):
        run = run + 1 if i > 0 and xs[i] == xs[i - 1] else 1
        if run > best:
            best = run
    return best


def middle(xs):
    if not xs:
        return None
    return xs[len(xs) // 2]


def percent(part, whole):
    if whole == 0:
        return 0
    return part * 100 // whole
