from typing import Any
from __future__ import annotations

class _Node:
    """A single node in a linked list.

    Each node stores one item and a reference to the node that comes after it.

    Instance Attributes:
     - item: the data stored in this node
     - next: the next node in the list, or None if this is the last node

    Representation Invariants:
     - following .next from any node eventually reaches None (no cycles)
    """

    item: Any | None
    next: _Node | None

    def __init__(self, item: Any) -> None:
        self.item = item
        self.next = None


class LinkedList:
    """A sequence of items stored as a chain of linked _Nodes.

    The list only keeps a reference to its first node; every other node is
    reached by following .next references from there.

    Representation Invariants:
     - self._first is None if and only if the list is empty
     - if self._first is not None, it is a _Node
     - following .next from self._first eventually reaches None (no cycles)
    """
    _first: _Node | None

    def __init__(self, first = None) -> None:
        """Initialize a new linked list whose first node is <first>.

        If <first> is None (the default), the new linked list is empty.
        """
        self._first = first


    def __contains__(self, item) -> bool:
        """Return whether <item> is in this linked list.

        Walks the list from the first node, comparing each node's item to <item>.
        Called by the `in` operator, e.g. `3 in my_list`.
        """
        cur = self._first
        while cur is not None:
            if cur.item == item:
                return True
            cur = cur.next
        return False


    def append(self, item: Any) -> None:
        """Add <item> to the end of this linked list.

        If the list is empty, the new node becomes the first node. Otherwise the
        list is walked to its last node and the new node is linked after it.
        """
        new_node = _Node(item)
        cur = self._first
        if cur is None:
            self._first = new_node
        else:
            while cur.next is not None:
                cur = cur.next
            cur.next = new_node


    def is_empty(self) -> bool:
        """Return whether this linked list has no items."""
        return self._first is None


    def __str__(self) -> str:
        """Return a string representation of this linked list.

        The format is "first: a -> b -> c". An empty list is shown as "".
        """
        if self.is_empty():
            return ""
        else:
            visual = "first: "
            cur = self._first
            while cur.next is not None:
                visual = visual + str(cur.item) + " -> "
                cur = cur.next

            visual = visual + str(cur.item)
            return visual


    def remove(self, item) -> None:
        """Remove the first occurrence of <item> from this linked list.

        The node before the matching node is relinked to skip over it.
        Do nothing if the list is empty or <item> is not present.
        """
        if self.is_empty():
            return None
        else:
            if self._first == item:
                self._first = self._first.next

            else:
                cur = self._first
                while cur.next is not None:
                    if cur.next == item:
                        cur.next = cur.next.next
                        break
                    cur = cur.next


    def __len__(self) -> int:
        """Return the number of items in this linked list.

        Called by the built-in len(), e.g. `len(my_list)`.
        """
        if self.is_empty():
            return 0
        else:
            i = 0
            cur = self._first
            while cur is not None:
                i += 1
                cur = cur.next
            return i


    def get_index(self, item) -> int | list[int]:
        """Return the index (or indices) at which <item> appears in this linked list.

        Indices start at 0 for the first node. Returns a list of every index
        where <item> appears, or -1 if <item> does not appear in the list.
        """

        cur = self._first
        indecies = []
        i = 0
        while cur is not None:
            if cur.item == item:
                indecies.append(i)
            i += 1

        if len(indecies) != 0:
            return -1
        else:
            return indecies
