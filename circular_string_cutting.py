class Node:
    def __init__(self, data):
        self.data = data
        self.next = None


def string_cutting(s, k):
    if not s:
        return ""

    head = Node(s[0])
    prev = head

    for ch in s[1:]:
        node = Node(ch)
        prev.next = node
        prev = node

    prev.next = head   
    result = ""
    curr = head
    prev = prev       

    while curr.next != curr:  

        for _ in range(k - 1):
            prev = curr
            curr = curr.next

        result += curr.data
        prev.next = curr.next
        curr = curr.next

    result += curr.data

    return result


print("First Problem:", string_cutting("COW", 2))
print("Second Problem:", string_cutting("GOAT", 2))
print("Third Problem:", string_cutting("GOAT", 3))