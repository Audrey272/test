class card:
    def __init__(self, point_value, suit):
        self.point_value = point_value
        self.suit = suit
    def __str__(self):

        if self.point_value == 11:
            return f"jack of {self.suit}"
        elif self.point_value == 12:
            return f"queen of {self.suit}"
        elif self.point_value == 13:
            return f"king of {self.suit}"
        elif self.point_value == 14:
            return f"ace of{self.suit}"
        else:
            return f"{self.point_value} of {self.suit}"
    def value(self):
        return self.point_value