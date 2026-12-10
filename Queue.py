from typing import Any

class Queue:
    """A first-in-first-out (FIFO) queue of items.

    Items are added at the back with enqueue and removed from the front with
    dequeue, so items leave in the same order they arrived.

    Representation Invariants:
     - self._items is a list
     - the front of the queue (next item to dequeue) is self._items[-1]
     - the back of the queue (most recently enqueued item) is self._items[0]
    """

    _items: list[Any]

    def __init__(self, items: list[Any] = []):
        """Initialize a new queue containing <items>.

        <items> is ordered back-to-front: items[-1] is the front of the queue.
        If no items are given, the queue starts empty.
        """
        self._items = items


    def enqueue(self, item: Any) -> None:
        """Add <item> to the back of this queue."""
        self._items.insert(0, item)

    def dequeue(self) -> Any:
        """Remove and return the item at the front of this queue.

        Precondition:
         - this queue is not empty
        """
        item = self._items[-1]
        self._items.pop(-1)
        return item

    def __contains__(self, item: Any) -> bool:
        """Return whether <item> is in this queue.

        Called by the `in` operator, e.g. `3 in my_queue`.
        """
        if item in self._items:
            return True
        return False

    def __str__(self) -> str:
        """Return a string representation of this queue.

        Items are listed from the back of the queue to the front, starting with
        the word "beginning".
        """
        visual = "beginning "
        for item in self._items:
            visual = visual + str(item) + "-> "

        return visual

    def is_empty(self) -> bool:
        """Return whether this queue has no items."""
        return self._items == []


    def __len__(self) -> int:
        """Return the number of items in this queue."""
        return len(self._items)


if __name__ == "__main__":
    Q1 = Queue()
    Q1.enqueue(3)
    Q1.enqueue(5)
    Q1.enqueue(8)
    Q1.dequeue()
    Q1.enqueue(34)
    Q1.enqueue(1)
    Q1.dequeue()
    Q1.dequeue()
    Q1.dequeue()
    Q1.dequeue()
