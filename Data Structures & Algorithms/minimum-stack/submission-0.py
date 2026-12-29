class MinStack:

    def __init__(self):
        self.stack = []
        self.minslist = []

    def push(self, val: int) -> None:
        self.stack.append(val)

        if len(self.minslist) == 0:
            self.minslist.append(val)
        else:
            self.minslist.append(min(val, self.minslist[-1]))

    def pop(self) -> None:
        self.stack.pop()
        self.minslist.pop()

    def top(self) -> int:
        return self.stack[-1]

    def getMin(self) -> int:
        return self.minslist[-1]