class MyHashMap:

    def __init__(self):
        self.__container = []

    def put(self, key: int, value: int) -> None:
        for item in self.__container:
            if item[0] == key:
                item[1] = value
                break
        else:
            self.__container.append([key, value])

    def get(self, key: int) -> int:
        for item in self.__container:
            if item[0] == key:
                return item[1]
        return -1

    def remove(self, key: int) -> None:
        for item in self.__container:
            if item[0] == key:
                self.__container.remove(item)
                


# Your MyHashMap object will be instantiated and called as such:
# obj = MyHashMap()
# obj.put(key,value)
# param_2 = obj.get(key)
# obj.remove(key)