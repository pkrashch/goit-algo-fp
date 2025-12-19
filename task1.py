class Node:
    """A node in a singly linked list."""
    def __init__(self, data=None):
        self.data = data
        self.next = None

class LinkedList:
    """Singly linked list implementation with required methods."""
    def __init__(self):
        self.head = None

    def append(self, data):
        """Adds a new node at the end of the list."""
        if not self.head:
            self.head = Node(data)
            return
        last = self.head
        while last.next:
            last = last.next
        last.next = Node(data)

    def print_list(self):
        """Prints the elements of the list."""
        curr = self.head
        while curr:
            print(curr.data, end=" -> ")
            curr = curr.next
        print("None")

    # --- TASK 1.1: Reversing the linked list ---
    def reverse(self):
        """Reverses the linked list by updating next pointers."""
        prev = None
        current = self.head
        while current:
            next_node = current.next  # Temporarily store the next node
            current.next = prev       # Change the pointer (reversing)
            prev = current            # Shift prev to the current node
            current = next_node       # Move to the next node in original list
        self.head = prev

    # --- TASK 1.2: Sorting the linked list (Insertion Sort) ---
    def insertion_sort(self):
        """Sorts the linked list using the Insertion Sort algorithm."""
        sorted_head = None
        current = self.head
        
        while current:
            next_node = current.next # Save next for the iteration
            sorted_head = self._sorted_insert(sorted_head, current)
            current = next_node
            
        self.head = sorted_head

    def _sorted_insert(self, sorted_head, new_node):
        """Helper to insert node into sorted portion of the list."""
        # Insert at the beginning if list is empty or new node is smaller than head
        if not sorted_head or new_node.data <= sorted_head.data:
            new_node.next = sorted_head
            return new_node
        else:
            # Locate the node before the point of insertion
            current = sorted_head
            while current.next and current.next.data < new_node.data:
                current = current.next
            new_node.next = current.next
            current.next = new_node
            return sorted_head

# --- TASK 1.3: Merging two sorted lists ---
def merge_sorted_lists(list1, list2):
    """Merges two sorted linked lists into a single sorted list."""
    dummy = Node() # Temporary dummy head
    tail = dummy
    
    l1 = list1.head
    l2 = list2.head
    
    while l1 and l2:
        if l1.data <= l2.data:
            tail.next = l1
            l1 = l1.next
        else:
            tail.next = l2
            l2 = l2.next
        tail = tail.next
        
    # Attach the remaining part of the non-empty list
    tail.next = l1 or l2
    
    merged_list = LinkedList()
    merged_list.head = dummy.next
    return merged_list

# --- Demonstration and Testing ---
if __name__ == "__main__":
    # Initialize list
    ll = LinkedList()
    for val in [40, 10, 30, 20]:
        ll.append(val)

    print("Initial list:")
    ll.print_list()

    # Test Reverse
    ll.reverse()
    print("Reversed list:")
    ll.print_list()

    # Test Sort
    ll.insertion_sort()
    print("Sorted list:")
    ll.print_list()

    # Test Merge
    ll_second = LinkedList()
    for val in [5, 15, 25]:
        ll_second.append(val)
    print("Second sorted list:")
    ll_second.print_list()

    final_list = merge_sorted_lists(ll, ll_second)
    print("Merged result:")
    final_list.print_list()