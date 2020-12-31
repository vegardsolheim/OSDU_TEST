class Point2(object):
    def __init__(self, x: float, y: float):
        self.__x = x
        self.__y = y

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

    def __get_bottom_left(self):
        return self.__bottom_left

    bottom_left = property(fget=__get_bottom_left)

    def __get_top_right(self):
        return self.__top_right

    top_right = property(fget=__get_top_right)

    def __get_wraps_right_left(self):
        return self.__wraps_right_left

    wraps_right_left = property(fget=__get_wraps_right_left)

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
