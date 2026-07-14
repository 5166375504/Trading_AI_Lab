class PositionManager:

    def __init__(self):
        self.positions = 0

    def open_position(self):
        self.positions += 1
        print(f"Posiciones abiertas: {self.positions}")

    def close_position(self):
        if self.positions > 0:
            self.positions -= 1
        print(f"Posiciones abiertas: {self.positions}")


if __name__ == "__main__":
    position = PositionManager()
    position.open_position()
    position.close_position()