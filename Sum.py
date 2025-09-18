class Sum:
    def __init__(self, n1=0, n2=0, sign="+"):
        self.num1 = n1
        self.num2 = n2
        self.sign = sign
        if self.sign != "/":
            self.answer = eval(f"{n1}{sign}{n2}")
        else:
            ans = str(eval(f"{n1}{sign}{n2}"))
            if int(float(ans)) == float(ans):
                ans = int(float(ans))
            elif len(ans.split(".")[1]) < 2:
                ans = float(ans)
            else:
                ans = float("{0:.2f}".format(float(ans)))
            self.answer = ans

        if self.sign == "/":
            self.sign = "÷"
        elif self.sign == "*":
            self.sign = "×"

    def __str__(self):
        return f"Sum({self.num1} {self.sign} {self.num2}) = {self.answer}"

    @property
    def question(self):
        return f"{self.num1} {self.sign} {self.num2}"

    @property
    def toString(self):
        return f"{self.num1} {self.sign} {self.num2} = {self.answer}"
