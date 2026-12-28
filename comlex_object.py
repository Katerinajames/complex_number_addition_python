class Complex:
    def __init__(self, real, img):
        self.real = real
        self.img = img

    def __add__(self, other):
        return Complex(self.real + other.real, self.img + other.img)

    def __str__(self):
        return "%s + i%s" % (self.real, self.img)

print("------------------------")
p = Complex(2, 3)
p1 = Complex(2, 3)
c3 = p + p1
print("Sum of complex number :", c3)
