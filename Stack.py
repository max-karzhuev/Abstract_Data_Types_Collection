from typing import Any

class Stack:
    """A last-in-first-out (LIFO) stack of items.

    Items are added with push and removed with pop, always at the top, so the
    most recently pushed item is the first one popped.

    Representation Invariants:
     - self._items is a list
     - the top of the stack is self._items[-1]
     - the bottom of the stack is self._items[0]
    """

    _items: list[Any]

    def __init__(self, items: list[Any] = []) -> None:
        """Initialize a new stack containing <items>.

        <items> is ordered bottom-to-top: items[-1] is the top of the stack.
        If no items are given, the stack starts empty.
        """
        self._items = items


    def __str__(self) -> str:
        """Return a string representation of this stack.

        Starts with "Top:", then lists one item per line from the top of the
        stack down to the bottom.
        """
        visual = "Top: \n"
        i = 1
        while i <= len(self._items):
            visual = visual + str(self._items[-i]) + "\n"

        return visual


    def __len__(self) -> int:
        """Return the number of items in this stack."""
        return len(self._items)


    def is_empty(self) -> bool:
        """Return whether this stack has no items."""
        return self._items == None


    def push(self, item: Any) -> None:
        """Add <item> to the top of this stack."""
        self._items.append(item)


    def pop(self) -> Any:
        """Remove and return the item at the top of this stack.

        Precondition:
         - this stack is not empty
        """
        item = self._items[-1]
        self._items.pop(-1)
        return item


    def __contains__(self, item: Any) -> bool:
        """Return whether <item> is in this stack.

        Called by the `in` operator, e.g. `3 in my_stack`.
        """
        return item in self._items
    