class Node:
    def __init__(self, value : int):
        self.value = value
        self.next : Node = None

class LinkedList:
    def __init__(self, value : int):
        new_node = Node(value)
        self.head = new_node
        self.tail = new_node
        self.length = 1

    def append(self, value : int):
        new_node = Node(value)

        if self.head is None:
            self.head = new_node
            self.tail = new_node        
        else:
            self.tail.next = new_node
            self.tail = new_node
        
        self.length += 1

        return True
    
    def pop(self):
        if self.head is None:
            return None
        
        popped_node = self.tail

        if self.head.next is None:
            self.head = None
            self.tail = None
        else:
            temp = self.head

            while temp.next.next is not None:
                temp = temp.next
            
            temp.next = None
            self.tail = temp

        self.length -= 1
        return popped_node.value
        
    def prepend(self, value):
        # create a node
        # add to the beggining
        pass

    def insert(self, index, value):
        # create a node
        # add to the index
        pass

    def print_list(self):
        temp = self.head
        while temp is not None:
            print(temp.value, end=" ")
            temp = temp.next

my_linked_list = LinkedList(3)

my_linked_list.append(3)
my_linked_list.append(4)
my_linked_list.append(5)

print("LL: ")
my_linked_list.print_list()
print("\nsize: ", my_linked_list.length)
print("\n****")

print("removed:", my_linked_list.pop())

print("LL: ")
my_linked_list.print_list()
print("\nsize: ", my_linked_list.length)
print("\n****")

print("removed:", my_linked_list.pop())

print("LL: ")
my_linked_list.print_list()
print("\nsize: ", my_linked_list.length)
print("\n****")