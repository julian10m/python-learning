# n edges = n vertices
# R -> circumradius
# alpha = (n - 2) * 180 / n
# s = 2 * R * sin (pi / n)
# a = R * cos (pi / n)
# area = n * s * a / 2
# perimeter = n * s

import numbers
import math


class Polygon:
    def __init__(self, n, R):
        if not isinstance(n, int) or n < 3:
            raise ValueError(
                "The number of edges/vertices must be an integer >= 3")
        if not (isinstance(R, numbers.Real) and R > 0):
            raise ValueError(
                "The circumradius must be a real number greater than 0")
        self._n = n
        self._R = R

    def lazy(fn):
        def inner(self):
            attr_name = f"_{fn.__name__}"
            if not hasattr(self, attr_name):
                # print(f"Calulating {fn.__name__}")
                setattr(self, attr_name, fn(self))
            return getattr(self, attr_name)
        return inner

    @ property
    @lazy
    def count_edges(self):
        return self._n

    @ property
    @lazy
    def count_vertices(self):
        return self.count_edges

    @ property
    @lazy
    def circumradius(self):
        return self._R

    @ property
    @lazy
    def interior_angle(self):
        return (self._n - 2) * 180 / self._n

    @ property
    @lazy
    def edge_length(self):
        return 2 * self._R * math.sin(math.pi / self._n)

    @ property
    @lazy
    def apothem(self):
        return self._R * math.cos(math.pi / self._n)

    @ property
    @lazy
    def perimeter(self):
        return self._n * self.edge_length

    @ property
    @lazy
    def area(self):
        return self.perimeter * self.apothem / 2

    def __repr__(self):
        n, R = self._n, self._R
        return f"Polygon({n=}, {R=})"

    def __eq__(self, __o):
        if isinstance(__o, self.__class__):
            return (self.count_edges == __o.count_edges
                    and self.circumradius == __o.circumradius)
        else:
            return NotImplemented

    def __gt__(self, __o):
        if isinstance(__o, self.__class__):
            return self.count_edges > __o.count_edges
        else:
            return NotImplemented


class PolygonsSeq:
    def __init__(self, m, R):
        if not isinstance(m, int) or m < 3:
            raise ValueError(
                "The number of edges/vertices must be an integer >= 3")
        if not (isinstance(R, numbers.Real) and R > 0):
            raise ValueError(
                "The circumradius must be a real number greater than 0")
        self._m = m
        self._R = R
        self._list = [Polygon(n, R) for n in range(3, m + 1)]

    @property
    def max_efficiency_polygon(self):
        return self._list[-1]

    def __len__(self):
        return self._m - 2

    def __getitem__(self, s):
        return self._list[s]

    def __repr__(self):
        n, R = self._m, self._R
        return f"Polygons({n=}, {R=})"


class Polygons:
    def __init__(self, m, R):
        if not isinstance(m, int) or m < 3:
            raise ValueError(
                "The number of edges/vertices must be an integer >= 3")
        if not (isinstance(R, numbers.Real) and R > 0):
            raise ValueError(
                "The circumradius must be a real number greater than 0")
        self._m = m
        self._R = R

    @property
    def max_efficiency_polygon(self):
        return list(self)[-1]

    def __len__(self):
        return self._m - 2

    def __iter__(self):
        return PolygonsIter(self._m, self._R)

    def __repr__(self):
        n, R = self._m, self._R
        return f"Polygons({n=}, {R=})"


class PolygonsIter:
    def __init__(self, m, R):
        if not isinstance(m, int) or m < 3:
            raise ValueError(
                "The number of edges/vertices must be an integer >= 3")
        if not (isinstance(R, numbers.Real) and R > 0):
            raise ValueError(
                "The circumradius must be a real number greater than 0")
        self._m = m
        self._R = R
        self._idx = 3

    def __iter__(self):
        return self

    def __next__(self):
        if self._idx > self._m:
            raise StopIteration
        else:
            polygon = Polygon(self._idx, self._R)
            self._idx += 1
            return polygon


def test_polygon():
    rel_tol = 0.001
    abs_tol = 0.001

    try:
        Polygon(2, 5)
        assert False, "Should not be allowed to create a polygon with less than 3 sides"
    except ValueError:
        pass

    n, R = 3, 1
    p = Polygon(n, R)
    assert str(p) == f"Polygon(n=3, R=1)", f"actual: {str(p)}"
    assert p.count_vertices == n, f"actual: {p.count_vertices}"
    assert p.count_edges == n
    assert p.circumradius == R

    n, R = 4, 1
    p = Polygon(n, R)
    assert math.isclose(p.area, 2.0, abs_tol=abs_tol, rel_tol=rel_tol)
    assert math.isclose(p.edge_length, math.sqrt(
        2), abs_tol=abs_tol, rel_tol=rel_tol)
    assert math.isclose(p.perimeter, 4 * math.sqrt(2),
                        abs_tol=abs_tol, rel_tol=rel_tol)
    assert math.isclose(p.apothem, 0.707, abs_tol=abs_tol, rel_tol=rel_tol)

    n, R = 7, 1
    p = Polygon(n, R)
    assert math.isclose(p.interior_angle, 128.57143, abs_tol=abs_tol,
                        rel_tol=rel_tol), f"actual: {p.interior_angle}"

    p1, p2, p3, p4, p5 = Polygon(3, 10), Polygon(
        10, 10), Polygon(10, 10), Polygon(15, 2), Polygon(15, 20)
    assert p1 < p2
    assert p2 == p3
    assert p3 < p4
    assert p4 != p5
    assert p5 > p1


test_polygon()
p = Polygon(10, 1)
print(p.count_edges)
print(p.count_edges)
pols = Polygons(10, 2)
for p in pols:
    print(p)
print(pols.max_efficiency_polygon)
