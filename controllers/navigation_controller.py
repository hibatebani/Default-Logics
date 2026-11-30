class Navigation:
    def __init__(self):
        self.history, self.idx = ["main"], 0
        """
        parcoures entre les pages , go forward , back 
        """
    @property
    def current(self):
        return self.history[self.idx]

    def go(self, page):
        if page == self.current:
            return
        self.history = self.history[: self.idx + 1] + [page]
        self.idx += 1

    def can_back(self):
        return self.idx > 0

    def can_forward(self):
        return self.idx < len(self.history) - 1

    def back(self):
        if self.can_back():
            self.idx -= 1

    def forward(self):
        if self.can_forward():
            self.idx += 1
