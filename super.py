class Bird:
    def __init__(self):
        print("Bird initialized")
    def who_Is_This(self):
        print("This is a bird")
    def swim(self):
        print("Swim Faster")

class Penguin(Bird):
    def __init__(self):
        super().__init__()
        print("Penguin initialized")

    def who_Is_This(self):
        print("This is a penguin")

    def swim(self):
        print("Swim like a penguin")

peggy = Penguin()
peggy.who_Is_This()
peggy.swim()