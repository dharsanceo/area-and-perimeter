class Circle:
    def __init__(self, r):
        self.r = r
    def area(self):
        return 3.14 * self.r**2
    def perimeter(self):
        return 2 * 3.14 * self.r
c = Circle(float(input("Enter radius: ")))
print(c.area(), c.perimeter())
