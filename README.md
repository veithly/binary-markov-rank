# binary-markov-rank

Index binary strings by the frequency of their four adjacent pairs. This
standalone, pure Python module counts distinct strings sharing a start bit
and a transition table. It also encodes a string as an exact integer rank
or retrieves a chosen member in lexicographic order, without enumerating
the class. Python 3.9+, no dependencies.

## Examples

    >>> from markov_type import signature, size, rank, unrank
    >>> key = signature("0100110")
    >>> key
    (0, (1, 2, 2, 1))
    >>> size(*key)
    6
    >>> rank("0100110")
    2
    >>> unrank(*key, 2)
    '0100110'
    >>> [unrank(*key, j) for j in range(size(*key))]
    ['0010110', '0011010', '0100110', '0101100', '0110010', '0110100']
    >>> size(0, (3, 0, 0, 2))  # Loops in disconnected components.
    0

To sample uniformly, draw an unbiased integer between zero (inclusive)
and the size (exclusive), then call `unrank`. A string is always nonempty;
one bit is a valid string with no observed transitions. Counts are
nonnegative integers ordered `(00, 01, 10, 11)`. An impossible table has
size zero; requesting an index at least as large as the size raises
`IndexError`. Negative indices are rejected with `ValueError`.

## Why it works

Write `(a,b,c,d)` for the counts, and `s` for the initial bit. A walk must
end at `s+b-c`. When this is a bit, collapsing repeats gives a unique
alternating sequence with `c+1-s` zero-runs and `b+s` one-runs. The remaining
freedom consists of weak compositions of the `a` extra zeros and `d` extra
ones into their respective runs. Having no run for a bit is possible only
when its repeat count is zero. This distinction excludes disconnected
tables that would pass an endpoint-only check.

If there are L repeats to distribute over R remaining runs of the current
bit, the fraction of completions starting with a repeat is
`L/(L+R-1)`. When the denominator is zero, a repeat is impossible. Updating
a single exact count by this ratio at each bit gives both indexing
operations. They require at most two binomial coefficients initially and
a linear number of integer operations afterward. Large ranks use Python
big integers; bit complexity is not linear. The returned string requires
linear space.

## Tests

    python -B -m unittest -q
    python -B -m doctest README.md

These cover all 8,190 nonempty words through length 12, all tables of up to
eight transitions, random access, disconnected tables, and large integers.

MIT licensed.
