class Stack:

    def __init__(self):
        self._items = []

    def push(self, item) -> None:
        self._items.append(item)

    def pop(self):
        if self.is_empty():
            raise IndexError("Empty stack")
        return self._items.pop()

    def peek(self):
        return self._items[-1] if self._items else None

    def is_empty(self) -> bool:
        return len(self._items) == 0

    def __repr__(self):
        return str(self._items)


class HanoiTower:

    def __init__(self, num_disks: int):
        self.num_disks = num_disks
        self.pegs = {
            'A': Stack(),
            'B': Stack(),
            'C': Stack()
        }
        for disk in range(num_disks, 0, -1):
            self.pegs['A'].push(disk)
        self.moves = 0

    def _move_disk(self, source: str, target: str) -> None:
        disk = self.pegs[source].pop()
        self.pegs[target].push(disk)
        self.moves += 1
        print(f"Step {self.moves}: Move disk {disk} from {source} to {target}")
        self._print_state()

    def _move_disks(self, num: int, source: str, target: str, auxiliary: str) -> None:
        if num == 1:
            self._move_disk(source, target)
        else:
            self._move_disks(num - 1, source, auxiliary, target)
            self._move_disk(source, target)
            self._move_disks(num - 1, auxiliary, target, source)

    def _print_state(self) -> None:
        print(f"A: {self.pegs['A']}")
        print(f"B: {self.pegs['B']}")
        print(f"C: {self.pegs['C']}")
        print()

    def solve(self) -> None:
        print(f"Solving Tower of Hanoi with {self.num_disks} disks\n")
        print("Initial state:")
        self._print_state()

        self._move_disks(self.num_disks, 'A', 'C', 'B')

        print(f"Completed in {self.moves} moves!")


if __name__ == "__main__":
    n = int(input("Enter number of disks: "))
    tower = HanoiTower(n)
    tower.solve()