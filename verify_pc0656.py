"""Finite exact tests for the three-colour transfer argument.

Run with python3 -I -B verify_pc0656.py. All checks are deterministic.
No check here asserts convergence, an asymptotic rank result or a Gibbs limit.
"""

from fractions import Fraction as Q
from itertools import permutations, product
from random import Random

C = range(3)


def check(ok, what):
    if not ok:
        raise AssertionError(what)


def kernel(t, a, b):
    return t if a == b else 1


def transfer(t, weights, data):
    return tuple(sum(kernel(t, a, b) * weights[a] * data[a] for a in C) for b in C)


def inverse(t, weights, rhs):
    mass = sum(rhs) / (t + 2)
    return tuple((rhs[a] - mass) / ((t - 1) * weights[a]) for a in C)


def rank(rows):
    """Rational row reduction, including rectangular and singular controls."""
    rows = [[Q(x) for x in row] for row in rows]
    r = 0
    for j in range(len(rows[0])):
        first = next((i for i in range(r, len(rows)) if rows[i][j]), None)
        if first is None:
            continue
        rows[r], rows[first] = rows[first], rows[r]
        for i in range(r + 1, len(rows)):
            if rows[i][j]:
                q = rows[i][j] / rows[r][j]
                rows[i] = [x - q*y for x, y in zip(rows[i], rows[r])]
        r += 1
    return r


def check_local():
    rng = Random(656)
    cases = 1000
    for i in range(cases):
        t = (Q(1, 2**64), Q(2**64-1, 2**64), Q(rng.randint(1, 999), 1000))[i % 3]
        w = tuple(Q(rng.randint(1, 500), rng.randint(1, 500)) for _ in C)
        g = [[Q(rng.randint(-500, 500), rng.randint(1, 500)) for _ in C] for _ in C]
        rhs = tuple(sum(kernel(t, a, b)*w[a]*g[a][b] for a in C) for b in C)
        f = inverse(t, w, rhs)
        check(transfer(t, w, f) == rhs, "failed conditional replacement")
        check(sum(rhs) == (t+2)*sum(w[a]*f[a] for a in C), "wrong column sum")
        for perm in permutations(C):
            def relabel(v):
                return tuple(v[a] for a in perm)
            other = inverse(t, relabel(w), relabel(rhs))
            check(other == relabel(f), "replacement lost colour symmetry")

        x, y, z = w
        p = (t*y-z)/(x+t*y+z)
        q = (y-t*z)/(x+y+t*z)
        check(p < q, "pin order")
        score = (0, 1, -1)
        u = tuple((2*d-p-q)/(p-q) for d in score)
        for pin, sign in [(1, 1), (2, -1)]:
            v = [kernel(t, a, pin) * w[a] for a in C]
            check(sum(v[a] * u[a] for a in C) == sign * sum(v), "pin normalization")

    for t, w, expected in [(Q(1), (1, 2, 3), 1), (Q(1, 2), (1, 0, 3), 2)]:
        check(rank([[kernel(t, a, b)*w[a] for a in C] for b in C]) == expected,
              "singular transfer control")
        try:
            inverse(t, w, (1, 2, 3))
        except ZeroDivisionError:
            continue
        raise AssertionError("accepted singular inverse")
    print(f"PASS: {cases} exact replacements, all 6 permutations, pin means, singular controls")


def check_tensor():
    """Compare a direct layer sum with inversion by one coordinate at a time."""
    rng = Random(1307)
    for n in range(1, 5):
        sites = tuple(product(C, repeat=n))
        t = Q(2, 7)
        w = {a:Q(rng.randint(1, 100), rng.randint(1, 100)) for a in sites}
        f = {a:Q(rng.randint(-100, 100), rng.randint(1, 100)) for a in sites}
        val = {b:sum(t**sum(x == y for x, y in zip(a, b))*w[a]*f[a] for a in sites)
               for b in sites}
        for j in range(n):
            for v in product(C, repeat=n-1):
                keys = [v[:j] + (a,) + v[j:] for a in C]
                result = inverse(t, (1, 1, 1), [val[a] for a in keys])
                val.update(zip(keys, result))
        check(all(val[a] == w[a]*f[a] for a in sites), "tensor inverse")
    print("PASS: direct layer transfer and coordinate inversion for widths 1 through 4")


def contract(nodes, hidden, edges, pins, denominator, mask=-1):
    """Sum the hidden spins, scaling each edge by the denominator.

    The mask is either -1 (exact integers) or one less than a power of
    two (reduction modulo that power after each elimination).
    """
    def factor(scope, fun):
        return tuple(scope), {a:fun(*a) for a in product(C, repeat=len(scope))}

    factors = [factor((u, v), lambda a, b: denominator if a != b else 1)
               for u, v in edges]
    for u, m in pins.items():
        factors.append(factor((u,), lambda a: denominator**m if a else 1))
    todo = set(hidden)
    while todo:
        def neighbours(u):
            return {v for scope, _ in factors if u in scope for v in scope if v != u}

        u = min(todo, key=lambda v:(len(neighbours(v)), v))
        todo.remove(u)
        tail = tuple(sorted(neighbours(u)))
        bag = (u,) + tail
        indices = [(tuple(bag.index(v) for v in scope), table)
                   for scope, table in factors if u in scope]
        factors = [(scope, table) for scope, table in factors if u not in scope]

        def subtotal(*a):
            total = 0
            for colour in C:
                cfg = (colour,) + a
                value = 1
                for idx, table in indices:
                    value *= table[tuple(cfg[i] for i in idx)]
                total += value
            return total & mask

        factors.append(factor(tail, subtotal))

    terminals = tuple(u for u in nodes if u not in hidden)

    def entry(a):
        values = dict(zip(terminals, a))
        result = 1
        for scope, table in factors:
            result *= table[tuple(values[u] for u in scope)]
        return result & mask

    states = tuple(product(C, repeat=len(terminals)//2))
    return [[entry(a+b) for b in states] for a in states]


def adjacent(v):
    for i, value in enumerate(v):
        for delta in (-1, 1):
            yield v[:i] + (value+delta,) + v[i+1:]


def split_graph(width, offset, transverse=()):
    """Cut the solid at the input and the two output sections.

    In the plane reproduce the original elbow convention (retain shared
    odd fringe, pin other missing neighbours). With transverse sides retain
    every odd fringe spin touching the interior, including pendant spins.
    Terminal-only factors are omitted in both cases.
    """
    b = width - 1
    rectangle = tuple(product(*(range(n) for n in transverse)))
    section = tuple(product(range(width), rectangle))
    ins = tuple((-2, i) + w for i, w in section)
    outs = tuple(((2, i) if i < b else (0, b+2)) + w for i, w in section)
    fixed = ins + outs
    levels = (-1, 0, 1) if b > 0 else (-1, 0)
    body = tuple((z, i) + w for z in levels for i, w in section)
    body += tuple((z, b+1) + w for z in (-1, 0) for w in rectangle)
    solid = set(fixed + body)
    fringe = {v for u in body for v in adjacent(u) if v not in solid
              and (sum(v) + offset) % 2}
    if not transverse:
        fringe = {v for v in fringe if sum(u in solid for u in adjacent(v)) >= 2}
    hidden = body + tuple(sorted(fringe))
    nodes = fixed + hidden
    positions = {u:i for i, u in enumerate(nodes)}
    edges = [(u, v) for u in nodes for v in adjacent(u)
             if v in positions and positions[u] < positions[v] and v not in fixed]
    pins = {u:sum(v not in positions for v in adjacent(u)) for u in hidden}
    return nodes, hidden, edges, pins


def elbow(offset, cut=False, denominator=2):
    """Planar two-site regression and severed-input control."""
    nodes, hidden, edges, pins = split_graph(2, offset)
    if cut:
        edges.remove(((-2, 0), (-1, 0)))
    return contract(nodes, hidden, edges, pins, denominator)


def check_elbow():
    for offset in (0, 1):
        got = (rank(elbow(offset)), rank(elbow(offset, cut=True)),
               rank(elbow(offset, denominator=1)))
        print(f"Elbow offset {offset}, full / severed input / t=1 ranks: {got}")
        check(got == (9, 3, 1), "elbow rank or negative control")
    print("PASS: paired-port planar matrices and negative controls")


def determinant(rows):
    """Fraction-free elimination on an integer matrix."""
    a = [row[:] for row in rows]
    last = sign = 1
    for j in range(len(a)-1):
        p = next((i for i in range(j, len(a)) if a[i][j]), None)
        if p is None:
            return 0
        if p != j:
            a[p], a[j] = a[j], a[p]
            sign = -sign
        for i in range(j+1, len(a)):
            for k in range(j+1, len(a)):
                num = a[j][j]*a[i][k]-a[i][j]*a[j][k]
                a[i][k], rem = divmod(num, last)
                check(rem == 0, "nonexact division")
        last = a[j][j]
    return sign*a[-1][-1]


def taylor_matrix(graph, degree):
    """Exact coefficients through degree at t = 1/(1+9z).

    Scale each edge by 1+x, where t = 1/(1+x). Each of the mass spin
    assignments contributes (1+x)**j with j at most the edge count E.
    Every coefficient lies between 0 and mass * 2**E < base.
    Evaluation at base modulo base**(degree+1) packs the requested
    coefficients without carries. All contractions use this same ring.
    """
    nodes, hidden, edges, pins = graph
    mass = 3**len(hidden)
    bits = mass.bit_length() + len(edges) + sum(pins.values())
    base = 1 << bits
    mask = (1 << (bits*(degree+1))) - 1
    packed = contract(nodes, hidden, edges, pins, base+1, mask)

    def unpack(value):
        # Average over the hidden spins. A term of degree k involves at
        # most 2k such spins, so x = 9z clears its probability denominator.
        series = []
        for k in range(degree+1):
            coeff, rem = divmod((value & (base-1)) * 9**k, mass)
            check(rem == 0, "nonintegral Taylor coefficient")
            series.append(coeff)
            value >>= bits
        check(series[0] == 1, "wrong constant coefficient")
        return series

    return [[unpack(value) for value in row] for row in packed]


def anchored_differences(matrix, width):
    """Remove row and column units, then apply tensor differences."""
    def divide(num, den):
        # Formal division by a series with constant term one.
        check(den[0] == 1, "nonunit denominator")
        out = []
        for k, value in enumerate(num):
            out.append(value - sum(den[j]*out[k-j] for j in range(1, k+1)))
        return out

    # Divide entry (i,j) by the product of entries (i,0) and (0,j).
    # The common scalar at (0,0) is immaterial to the order.
    data = [[divide(divide(v, row[0]), matrix[0][j]) for j, v in enumerate(row)]
            for row in matrix]
    for digit in range(width):
        step = 3**digit
        for i in range(len(data)):
            zero = i - (i//step % 3)*step
            if i == zero:
                continue
            for j in range(len(data)):
                data[i][j] = [a-b for a, b in zip(data[i][j], data[zero][j])]
        for j in range(len(data)):
            zero = j - (j//step % 3)*step
            if j == zero:
                continue
            for row in data:
                row[j] = [a-b for a, b in zip(row[j], row[zero])]
    return data


def determinant_certificate(graph, width):
    """Certify the order without assuming the forest expansion.

    The parameter change has nonzero derivative, the edge scalings and
    row/column divisors are units at zero, and the differences are
    invertible. Try half the observed diagonal orders as row and column
    powers. The diagonal alone proves nothing. Check divisibility for
    every entry and nonsingularity of the resulting constant matrix.
    """
    matrix = taylor_matrix(graph, 4*width)
    check(len(matrix) == 3**width, "wrong transfer size")
    data = anchored_differences(matrix, width)
    powers = []
    for i, row in enumerate(data):
        first = next((k for k, value in enumerate(row[i]) if value), None)
        check(first is not None and first % 2 == 0, ("diagonal order", i, first))
        powers.append(first//2)
    leading = []
    for i, row in enumerate(data):
        constants = []
        for j, entry in enumerate(row):
            k = powers[i] + powers[j]
            check(not any(entry[:k]), ("premature coefficient", i, j, k))
            constants.append(entry[k])
        leading.append(constants)
    coefficient = determinant(leading)
    check(coefficient != 0, "singular leading coefficient matrix")
    order = 2*sum(powers)

    # Also express this coefficient in the Fourier basis of the proof.
    # The two character matrices contribute (3**width)**(3**width),
    # u = -3z/(1+6z), and all remaining units have constant term one.
    size = len(matrix)
    det_l, rem = divmod(coefficient, size**size * (-3)**order)
    check(rem == 0 and det_l > 0, "invalid Fourier leading determinant")
    return order, det_l


def check_symbolic():
    for width in (1, 2, 3):
        name_4d = "4D turn" if width == 1 else "4D split"
        shapes = [("planar", width, ()), (name_4d, width, (1, 1))]
        if width > 1:
            shapes.append(("4D turn", 1, (width, 1)))
        for name, span, sides in shapes:
            results = [determinant_certificate(split_graph(span, offset, sides), width)
                       for offset in (0, 1)]
            orders, determinants = zip(*results)
            check(orders == (8*width*3**(width-1),)*2, ("order mismatch", orders))
            size = 3**width
            print(f"PASS: {name} width {width} ({size}x{size}), "
                  f"offsets 0, 1: exact orders at t=1 {orders}, det L {determinants}")
    for offset in (0, 1):
        check(determinant(elbow(offset, cut=True)) == 0, "determinant severance control")


def check_cut(width, dims, parity, ins, outs, solid, fringe):
    """Recover the interior independently by cutting the padded shafts."""
    fixed = ins + outs
    available = (solid | fringe) - set(fixed)
    start = (0, 0) + (0,)*len(dims)
    todo = [start]
    interior = {start}
    while todo:
        for v in adjacent(todo.pop()):
            if v in available and v not in interior:
                interior.add(v)
                todo.append(v)
    if not dims:
        interior -= {v for v in interior & fringe if sum(u in solid for u in adjacent(v)) == 1}

    # The matrix builder numbers the splitting coordinate from 0 to b.
    b = width-1
    nodes, hidden, edges, pins = split_graph(width, (parity-b) % 2, dims)

    def local(v):
        return (v[0], v[1]-b) + v[2:]

    check([local(v) for v in nodes[:len(fixed)]] == fixed, "cut terminal order")
    check({local(v) for v in hidden} == interior, "cut interior")
    cut = interior | set(fixed)
    expected = {frozenset((u, v)) for u in interior for v in adjacent(u) if v in cut}
    check(len(edges) == len(expected) and
          {frozenset((local(u), local(v))) for u, v in edges} == expected, "cut edges")
    check({local(u):m for u, m in pins.items()} ==
          {u:sum(v not in cut for v in adjacent(u)) for u in interior}, "cut pins")
    return interior


def check_ports():
    """Local separation and midpoint checks on padded shafts."""
    def distance(a, b):
        return sum(abs(i-j) for i, j in zip(a, b))

    cases = 0
    for width, dims, parity in product(range(1, 6), [(), (1,), (2,), (3,), (1, 2),
                                      (2, 2), (2, 3), (1, 2, 3), (2, 3, 2)], (0, 1)):
        a = 1-width
        wset = list(product(*(range(n) for n in dims)))
        section = list(product(range(a, 1), wset))
        ins = [(-2, i)+w for i, w in section]
        outs = [(2, i)+w if i < 0 else (0, 2)+w for i, w in section]
        plane = set(product(range(-6, 1), range(a, 1)))
        plane.update(product(range(1, 7), range(a, 0)))
        plane.update((0, j) for j in range(1, 7))
        plane.add((-1, 1))
        if a < 0:
            plane.add((1, 0))
        solid = {s+w for s in plane for w in wset}
        fringe = {v for u in solid for v in adjacent(u) if (sum(v)+parity) % 2} - solid
        nodes = solid | fringe
        interior = check_cut(width, dims, parity, ins, outs, solid, fringe)
        ports = []
        for ends in (ins, outs):
            near = [(u, v) for u in ends for v in adjacent(u) if v in nodes and v not in ends]
            check(len({v for _, v in near}) == len(near), "shared port")
            ports.append({v for _, v in near})
        check(not any(v in ports[1] for u in ports[0] for v in adjacent(u)),
              "adjacent opposite ports")
        for i, src in enumerate(ins):
            check(all(distance(src, dst) >= (4 if i == j else 5)
                      for j, dst in enumerate(outs)), "port distances")
            x, w = section[i]
            left = set(adjacent(src)) & interior
            right = set(adjacent(outs[i])) & interior
            primary = (-1, x)+w
            opposite = ((1, x) if x < 0 else (0, 1))+w
            extra = (sum(w)+parity) % 2
            want_left, want_right = {primary}, {opposite}
            if x == 0 and extra == 0:
                want_left.add((-2, 1)+w)
                want_right.add((-1, 2)+w)
            if x == -1 and extra == 1:
                want_right.add((2, 0)+w)
            check((left, right) == (want_left, want_right), "port lists")
            mids = ({v for u in left for v in adjacent(u)} &
                    {v for u in right for v in adjacent(u)} & interior)
            expected = {(0, x)+w}
            if x == 0:
                expected.add((-1, 1)+w)
            check(mids == expected, "midpoint list")
            for v in mids:
                near = set(adjacent(v))
                want = (left, right) if v[:2] == (-1, 1) else ({primary}, {opposite})
                check((near & left, near & right) == want, "midpoint incidences")
        for v in fringe:
            if sum(u in solid for u in adjacent(v)) > 1:
                check(v[:2] in {(-2, 1), (-1, 2), (2, 0), (1, 1)},
                      "unaccounted fringe coupling")
        cases += 1
    print("PASS: split and turn geometry cases:", cases)


if __name__ == "__main__":
    check_local()
    check_tensor()
    check_elbow()
    check_symbolic()
    check_ports()
