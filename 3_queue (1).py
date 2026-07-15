"""
Task 3: Queue
Implement a Queue from scratch (enqueue, dequeue, peek).
Demonstrate with a short sequence of operations, printing state after each.
"""


class Queue:
    """A Queue implemented from scratch using a Python list as raw storage (FIFO)."""

    def __init__(self):
        self.items = []

    def enqueue(self, value):
        """Add a value to the back of the queue. Time Complexity: O(1)"""
        self.items.append(value)

    def dequeue(self):
        """
        Remove and return the value at the front of the queue.
        Time Complexity: O(n) with a plain Python list (front removal shifts
        all remaining elements); would be O(1) with a linked-list-backed queue.
        """
        if self.is_empty():
            raise IndexError("dequeue from an empty queue")
        return self.items.pop(0)

    def peek(self):
        """Return the front value without removing it. Time Complexity: O(1)"""
        if self.is_empty():
            raise IndexError("peek from an empty queue")
        return self.items[0]

    def is_empty(self):
        return len(self.items) == 0

    def size(self):
        return len(self.items)

    def __str__(self):
        return str(self.items)


if __name__ == "__main__":
    print("=== Task 3: Queue ===\n")

    q = Queue()

    print("Enqueue 'Alice'")
    q.enqueue("Alice")
    print(f"  Queue state: {q}")

    print("Enqueue 'Bob'")
    q.enqueue("Bob")
    print(f"  Queue state: {q}")

    print("Enqueue 'Charlie'")
    q.enqueue("Charlie")
    print(f"  Queue state: {q}")

    print(f"Peek (front of queue): {q.peek()}")
    print(f"  Queue state: {q}")

    print("Dequeue ->", q.dequeue())
    print(f"  Queue state: {q}")

    print("Enqueue 'Dana'")
    q.enqueue("Dana")
    print(f"  Queue state: {q}")

    print("Dequeue ->", q.dequeue())
    print(f"  Queue state: {q}")

    print(f"\nFinal queue size: {q.size()}")

    """
    Sample Output:
    Enqueue 'Alice'
      Queue state: ['Alice']
    Enqueue 'Bob'
      Queue state: ['Alice', 'Bob']
    Enqueue 'Charlie'
      Queue state: ['Alice', 'Bob', 'Charlie']
    Peek (front of queue): Alice
      Queue state: ['Alice', 'Bob', 'Charlie']
    Dequeue -> Alice
      Queue state: ['Bob', 'Charlie']
    Enqueue 'Dana'
      Queue state: ['Bob', 'Charlie', 'Dana']
    Dequeue -> Bob
      Queue state: ['Charlie', 'Dana']

    Final queue size: 2
    """
