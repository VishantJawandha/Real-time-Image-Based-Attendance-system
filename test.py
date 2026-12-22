def A():
    def B():
        print("B")
        C()
    print("A")
    B()

def C():
    print("C")

A()
# C()
