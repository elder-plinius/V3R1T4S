"""Direct SG verification, positive subtraction moves, normal play."""
def exact(moves):
    if not moves or any(type(d) is not int or d <= 0 for d in moves) or len(set(moves)) != len(moves):
        raise ValueError("moves must be distinct positive integers")
    n = max(moves)
    history = []
    first = {}
    while True:
        i = len(history)
        option = {history[i - step] for step in moves if i >= step}
        history.append(next(j for j in range(len(moves) + 1) if j not in option))
        start = len(history) - n
        if start >= 0:
            key = tuple(history[start:])
            if key in first:
                return first[key], start - first[key]
            first[key] = start


def compare(moves, n, p):
    try:
        return max(moves) == n and exact(moves)[1] == p
    except ValueError:
        return False
