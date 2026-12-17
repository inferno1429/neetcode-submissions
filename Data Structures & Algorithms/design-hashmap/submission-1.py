class listNode:
    def __init__(self,key=-1,val=-1,next=None):
        self.key = key
        self.next = next
        self.val = val

class MyHashMap:

    def __init__(self):
        self.map = [listNode() for i in range(1000)]
    
    def hash(self,key):
        return key % len(self.map)

    def put(self, key: int, value: int) -> None:
        index = self.hash(key)
        curr = self.map[index]
        while curr.next:
            if curr.next.key == key:
                curr.next.val = value
                return
            curr = curr.next
        curr.next = listNode(key,value)

    def get(self, key: int) -> int:
        index = self.hash(key)
        curr = self.map[index].next
        while curr:
            if curr.key == key:
                return curr.val
            curr = curr.next
        return -1

    def remove(self, key: int) -> None:
        index = self.hash(key)
        curr = self.map[index]
        while curr and curr.next:
            if curr.next.key == key:
                curr.next = curr.next.next
                return
            curr = curr.next