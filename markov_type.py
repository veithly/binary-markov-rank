"""Rank and unrank finite binary words with prescribed transition counts."""
from math import comb
from operator import index


def _nat(n):
    n = index(n)
    if n < 0:
        raise ValueError("expected a nonnegative integer")
    return n


def _table(start, counts):
    s = _nat(start)
    if s > 1:
        raise ValueError("start must be 0 or 1")
    a, b, c, d = map(_nat, counts)
    return s, (a, b, c, d)


def _word(word):
    if not isinstance(word, str) or not word or set(word) - {"0", "1"}:
        raise ValueError("expected a nonempty string containing only 0 and 1")


def signature(word):
    """Return (first bit, (00, 01, 10, 11)) for a nonempty binary string."""
    _word(word)
    hist = [0] * 4
    s = cur = int(word[0])
    for ch in word[1:]:
        nxt = int(ch)
        hist[2 * cur + nxt] += 1
        cur = nxt
    return s, tuple(hist)


def _ways(loops, runs):
    if runs == 0:
        return int(loops == 0)
    return comb(loops + runs - 1, loops)


def _size(s, t):
    a, b, c, d = t
    if s + b - c not in (0, 1):
        return 0
    return _ways(a, c + 1 - s) * _ways(d, b + s)


def size(start, counts):
    """Number of realizable words, zero for an impossible transition table."""
    return _size(*_table(start, counts))


def _walk(s, t, serial, word):
    a, b, c, d = t
    total = _size(s, t)
    if not total or serial >= total:
        raise IndexError("no word at this index")
    loops = [a, d]
    runs = [c + 1 - s, b + s]
    digits = [str(s)] if word is None else None
    for i in range(1, 1 + sum(t)):
        remaining = loops[s] + runs[s] - 1
        same = total * loops[s] // remaining if remaining else 0
        zero = same if s == 0 else total - same
        if word is None:
            nxt = int(serial >= zero)
            serial -= nxt * zero
            digits.append(str(nxt))
        else:
            nxt = int(word[i])
            serial += nxt * zero
        total = zero if not nxt else total - zero
        if s == nxt:
            loops[s] -= 1
        else:
            runs[s] -= 1
            s = nxt
    return "".join(digits) if word is None else serial


def rank(word):
    """Zero-based lexicographic rank among all words with the same signature."""
    return _walk(*signature(word), 0, word)


def unrank(start, counts, serial):
    """Recover the lexicographically indexed member of a binary type class."""
    return _walk(*_table(start, counts), _nat(serial), None)
