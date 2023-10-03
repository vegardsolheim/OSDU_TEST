import typing

class Point2(object):
    def __init__(self, x: float, y: float):
        self.__x = x
        self.__y = y

    def __str__(self):
        return '[{}; {}]'.format(self.X, self.Y)

    def __get_x(self):
        return self.__x

    X = property(fget=__get_x)

    def __get_y(self):
        return self.__y

    Y = property(fget=__get_y)


class Algorithm(object):
    def __init__(self):
        # static
        pass

    @staticmethod
    def almost_equal(x, y, epsilon):
        rel_diff = abs(x - y) / (1.0 + 0.5 * (abs(x) + abs(y)))
        if epsilon == 0:
            return rel_diff == 0
        else:
            return rel_diff < epsilon

    @staticmethod
    def greater_than_or_equals(x, y, epsilon):
        return (x >= y) or Algorithm.almost_equal(x, y, epsilon)

    @staticmethod
    def less_than(x, y, epsilon):
        return (x < y) and not Algorithm.almost_equal(x, y, epsilon)

    @staticmethod
    def greater_than(x, y, epsilon):
        return (x > y) and not Algorithm.almost_equal(x, y, epsilon)


class SphericalBox2(object):
    def __init__(self, bottom_left: Point2, top_right: Point2):
        self.__bottom_left = bottom_left
        self.__top_right = top_right
        self.__wraps_right_left = (top_right.X < bottom_left.X)

    def __str__(self):
        return '[{},180; {}]->[-180,{}; {}]'.format(self.bottom_left.X, self.bottom_left.Y, self.top_right.X,
                                                    self.top_right.Y) if self.wraps_right_left \
            else '[{}; {}]->[{};{}]'.format(
            self.bottom_left.X, self.bottom_left.Y, self.top_right.X, self.top_right.Y)

    def __get_bottom_left(self):
        return self.__bottom_left

    bottom_left = property(fget=__get_bottom_left)

    def __get_top_right(self):
        return self.__top_right

    top_right = property(fget=__get_top_right)

    def __get_wraps_right_left(self):
        return self.__wraps_right_left

    wraps_right_left = property(fget=__get_wraps_right_left)

    def crosses_anti_meridian(self) -> bool:
        return self.wraps_right_left

    def __get_width(self):
        if self.top_right.X < self.bottom_left.X:  # anti-meridian
            width = (180 - self.bottom_left.X) + (self.top_right.X + 180)
        else:
            width = self.top_right.X - self.bottom_left.X
        return width

    width = property(fget=__get_width)

    def __get_height(self):
        return self.top_right.Y - self.bottom_left.Y

    height = property(fget=__get_height)

    def is_degenerate(self):
        return (self.bottom_left.X == self.top_right.X) or (self.bottom_left.Y == self.top_right.Y)

    def includes_this(self, other):
        if not isinstance(other, SphericalBox2):
            return False
        points = [Point2(other.bottom_left.X, other.bottom_left.Y),
                  Point2(other.bottom_left.X, other.top_right.Y),
                  Point2(other.top_right.X, other.top_right.Y),
                  Point2(other.top_right.X, other.bottom_left.Y)]
        is_inside = True
        for point in points:
            if self.wraps_right_left:
                is_inside = self.top_right.X >= point.X <= 180 or -180 <= point.X <= self.bottom_left.X
            else:
                is_inside = self.bottom_left.X <= point.X <= self.top_right.X
            is_inside = is_inside and self.bottom_left.Y <= point.Y <= self.top_right.Y
            if not is_inside:
                return is_inside
        return is_inside

    def extend_box(self, other):
        if not isinstance(other, SphericalBox2):
            return self
        # No wrapping at the poles, extend to the minimum bottom_left and maximum top_right corners
        y0 = min(self.bottom_left.Y, other.bottom_left.Y)
        y1 = max(self.top_right.Y, other.top_right.Y)
        # Compare west boundaries (stored in "left"). The extended box always starts with the smallest west longitude
        # also in case the box crosses the antimeridian (in which case the "right longitude" is smaller than
        # the "left", e.g., left=+170, right=-170)
        x0 = min(self.bottom_left.X, other.bottom_left.X)
        # Compare east boundaries (stored in "right"). Ensure continuity of longitudes in case antimeridian is crossed
        # in 1 or both boxes by temporarily adding 360 (such that "max" finds the most east boundary).
        x00 = self.top_right.X
        if self.wraps_right_left:  #  antimeridian crossing: add 360 to the top_right
            x00 += 360
        x10 = other.top_right.X
        if other.wraps_right_left:  # antimeridian crossing: add 360 to the top_right
            x10 += 360
        x1 = max(x00, x10)  # take the largest east longitude as top
        if x1 > 180: x1 = round(x1 - 360, 5) # re-create the antimeridian crossing; avoid random digits.
        return SphericalBox2(Point2(x0, y0), Point2(x1, y1))

    def intersect(self, other):
        if not isinstance(other, SphericalBox2):
            return None

        epsilon = 1e-10
        y0 = max(self.bottom_left.Y, other.bottom_left.Y)
        y1 = min(self.top_right.Y, other.top_right.Y)
        x0 = max(self.bottom_left.X, other.bottom_left.X)
        x1 = min(self.top_right.X, other.top_right.X)
        ok = False
        if Algorithm.greater_than_or_equals(y1, y0, epsilon):
            if self.wraps_right_left:
                ok, x0, x1 = self.__if_self_wraps_right_left(epsilon, ok, other, x0, x1)
            else:
                ok, x0, x1 = self.__if_not_self_wraps_right_left(epsilon, ok, other, x0, x1)
        if ok:
            return SphericalBox2(Point2(x0, y0), Point2(x1, y1))
        else:
            return None

    def __if_not_self_wraps_right_left(self, epsilon, ok, other, x0, x1):
        if other.wraps_right_left:
            if Algorithm.less_than(self.bottom_left.X, 0.0, epsilon):
                x0 = self.bottom_left.X
            if Algorithm.greater_than(self.top_right.X, 0.0, epsilon):
                x1 = self.top_right.X

            if x1 >= x0:
                ok = True
        else:
            if Algorithm.greater_than_or_equals(x1, x0, epsilon):
                ok = True
        return ok, x0, x1

    @staticmethod
    def __if_self_wraps_right_left(epsilon, ok, other, x0, x1):
        if other.wraps_right_left:
            ok = True
        else:
            if Algorithm.less_than(other.bottom_left.X, 0.0, epsilon):
                x0 = other.bottom_left.X
            if Algorithm.greater_than(other.top_right.X, 0.0, epsilon):
                x1 = other.top_right.X
            if Algorithm.greater_than_or_equals(x1, x0, epsilon):
                ok = True
        return ok, x0, x1


if __name__ == '__main__':
    bb1349 = {"BoundingBoxSouthBoundLatitude": 7.15,
              "BoundingBoxWestBoundLongitude": 167.65,
              "BoundingBoxEastBoundLongitude": -47.74,
              "BoundingBoxNorthBoundLatitude": 83.17
              }
    bb4517 = {"BoundingBoxSouthBoundLatitude": 40.0,
              "BoundingBoxWestBoundLongitude": -141.01,
              "BoundingBoxEastBoundLongitude": -44.0,
              "BoundingBoxNorthBoundLatitude": 83.17}
    sb1349 = SphericalBox2(Point2(bb1349['BoundingBoxWestBoundLongitude'], bb1349['BoundingBoxSouthBoundLatitude']),
                           Point2(bb1349['BoundingBoxEastBoundLongitude'], bb1349['BoundingBoxNorthBoundLatitude']))
    sb4517 = SphericalBox2(Point2(bb4517['BoundingBoxWestBoundLongitude'], bb4517['BoundingBoxSouthBoundLatitude']),
                           Point2(bb4517['BoundingBoxEastBoundLongitude'], bb4517['BoundingBoxNorthBoundLatitude']))
    result1 = sb1349.includes_this(sb4517)  # NAD27 includes Canada
    result2 = sb4517.includes_this(sb1349)  # Canada does not include NAD27
    sb001 = SphericalBox2(Point2(-40, -20), Point2(120, 80))
    sb002 = SphericalBox2(Point2(10, -20), Point2(-170, 80))
    sb003 = sb001.extend_box(sb002)
