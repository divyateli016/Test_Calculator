class Calculator:
    def fun_add(self,a,b):
        return a+b
    def fun_sub(self,a,b):
        return a-b
    def fun_multiply(self,a,b):
        return a*b
    def fun_divide(self,a,b):
        if b==0:
            raise ValueError("Number cannot be divisible by zero")
        else:
            return a/b