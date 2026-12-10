class MyHashSet:

    def __init__(self):
        self.__myHashSet = list()

    def add(self, key: int) -> None:
        if not self.contains(key):
            self.__myHashSet.append(key)

    def remove(self, key: int) -> None:
        try:
            self.__myHashSet.remove(key)
        except ValueError as m:
            print('Error:', m)

    def contains(self, key: int) -> bool:
        try:
            self.__myHashSet.index(key)
            return True
        except ValueError:
            return False


# Your MyHashSet object will be instantiated and called as such:
# obj = MyHashSet()
# obj.add(key)
# obj.remove(key)
# param_3 = obj.contains(key)