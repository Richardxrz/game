
class A:

    def __init__(self):
        self.content = "A class"
        self.b = self.B()

    def print_content(self):
        print(self.content)

    def _use_B(self):
        print(self.b.content)

    class B:

        def __init__(self):
            self.content = "B class"

        def print_content(self):
            print(self.content)

class C(A):

    def __init__(self):
        super().__init__()
        self.a = A()
        self.b = self.B()

        self.contentb = self.b.content
        self.contenta = self.a.content
        self.contentc = "C class"

    def print_contents(self):
        print(self.contenta)
        print(self.contentb)
        print(self.contentc)

def A1(a):
    x = a
    # print(x)

    def B(a):
        b = a
        # print(b)
        return b

    y = B(x)
    # print(y)
    list1 = [x, y]
    return x, y, list1

def outer_function():
    print("这是外部函数")
    
    def inner_function():
        print("这是内部函数")
    
    # 在外部函数内部调用内部函数
    inner_function()

# 调用外部函数

# 输出:
# 这是外部函数
# 这是内部函数

if __name__ == "__main__":
    a = A()
    a.print_content()

    b = A.B()
    b.print_content()

    a._use_B()

    c = C()
    c.print_contents()

    print(A1("test"))
    print(type(A1("test")))

    outer_function()