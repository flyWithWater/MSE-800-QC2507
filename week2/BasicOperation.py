import math

class ComplexNumber:

    def __init__(self, real=0, imaginary=0, polarR = 0, polarAngle = 0):
        self.real = real
        self.imaginary = imaginary
        self.polarR = polarR
        self.polarAngle = polarAngle
        
    @classmethod
    def fromPolarCoordinates(cls, polarR, polarAngle):
        real = polarR * math.cos(polarAngle)
        imaginary = polarR * math.sin(polarAngle)
        
        return cls(real,imaginary,polarR,polarAngle)
    @classmethod
    def fromCartesianCoordinates(cls,real:float, imaginary:float):
        polarR = math.sqrt(real ** 2 + imaginary ** 2)
        polarAngle = (math.atan2(imaginary, real))

        return cls(real, imaginary,polarR,polarAngle)



    def print(self):
        print(f"CartesianCoordinates: {self.real}", end="")

        if self.imaginary < 0:
            print(f"{self.imaginary}i  ", end="")
        else:
            print(f" + {self.imaginary}i  ", end="")

        print(f" -- PolarNumber: r={self.polarR} \u03b8={self.polarAngle} rads")

   


class BasicOperationOfComplextNumber:
    
    def add(x:ComplexNumber,y:ComplexNumber)->ComplexNumber:
        return ComplexNumber(x.real + y.real,x.imaginary + y.imaginary)
            


    def minus(x:ComplexNumber,y:ComplexNumber)->ComplexNumber:
        return ComplexNumber(x.real - y.real,x.imaginary - y.imaginary)
    
    def multiply(x:ComplexNumber,y:ComplexNumber)->ComplexNumber:
        return ComplexNumber((x.real*y.real - x.imaginary*y.imaginary),(x.real*y.imaginary + y.real * x.imaginary))
    
    def divide(dividend:ComplexNumber,divisor:ComplexNumber)->ComplexNumber:
        return ComplexNumber((dividend.real*divisor.real + dividend.imaginary*divisor.imaginary)/(divisor.real ** 2 + divisor.imaginary ** 2),(dividend.imaginary*divisor.real - dividend.real*divisor.imaginary)/(divisor.real ** 2 + divisor.imaginary ** 2))





def main():
    
    cn1 = ComplexNumber.fromCartesianCoordinates(2,4)
    cn1.print()
    cno1 =complex(2,4)
    
    
    
    cn2 = ComplexNumber.fromCartesianCoordinates(3,5)
    cn2.print()
    
    cno2 = complex(3,5)

    print("Result of the sum of complex numbers: ")
    result = BasicOperationOfComplextNumber.add(cn1,cn2)
    result.print()

    print("Result of the minus of complex numbers: ")
    result = BasicOperationOfComplextNumber.minus(cn1,cn2)
    result.print()

    print("Result of the multiplication of complex numbers: ")
    result = BasicOperationOfComplextNumber.multiply(cn1,cn2)
    result.print()

    print("Result of the division of complex numbers: ")
    result = BasicOperationOfComplextNumber.divide(cn1,cn2)
    result.print()

    resulto1 = cno1/cno2
    print("result of complex numbers using buil-in method of python:",resulto1)





if __name__ == '__main__':
    main()
