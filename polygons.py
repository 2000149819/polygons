class polygons:
    def __init__(self,sides, sidelength):
        self.sides = sides
        self.sidelength = sidelength

    def area(self, sidelength):
        if self.sides == 3:
            print("Area of a triangle: " + str(0.5 * sidelength ** 2))
            return 0.5 * sidelength ** 2
        elif self.sides == 4:
            print("Area of a square: " + str(sidelength ** 2))
            return sidelength ** 2
        else:
            return "Area calculation not supported for this polygon"
a = polygons(3, 4)
a.area(4)
b = polygons(4,5)
b.area(5)
        

