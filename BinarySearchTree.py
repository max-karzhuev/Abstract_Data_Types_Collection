# pyright: reportOptionalMemberAccess=false
from typing import Any


class BinarySearchTree:
    """A binary tree. Has an initial root, being the first node, and every node has _left and _right, as the children
    with _left being less than or equal to the parent and the right being greater than or equal to the parent
    Representation Invariants:
     - If self._root is None, then so are self._left and self._right.
       This represents an empty BST.
     - If self._root is not None, then self._left and self._right are BinarySearchTrees.
       This represents a non-empty BST.
     - (BST Property) If self is non-empty, all items in self._left are <= self._root,
       and all items in self._right are >= self._root.
    """

    _root: Any | None
    _left: BinarySearchTree | None
    _right: BinarySearchTree | None

    def __init__(self, root: Any | None) -> None:
        """Initialize a new BST containing only <root>.

        If <root> is None, the new BST is empty (_root, _left and _right are all None).
        Otherwise, <root> becomes the root value and _left and _right are empty BSTs.
        """
        if root == None:
            self._root = None
            self._left = None
            self._right = None
        else:
            self._root = root
            self._left = BinarySearchTree(None)
            self._right = BinarySearchTree(None)

    def is_empty(self) -> bool:
        """Return whether this BST is empty (i.e. has no root value)."""

        return self._root == None

    def __contains__(self, item: Any) -> bool:
        "Returns whether <item> is in this BST"
        if self.is_empty():
            return False
        elif item == self._root:
            return True
        elif item < self._root:
            return self._left.__contains__(item)
        else:
            return self._right.__contains__(item)

    def delete(self, item: Any) -> None:
        "delete *one* occurence of <item> in the BST. Do nothing if <item> isn't present"
        if self.is_empty():
            pass
        elif self._root == item:
            self.delete_root()
        elif item < self._root:
            self._left.delete(item)
        else:
            self._right.delete(item)


    def delete_root(self) -> None:
        """Deletes the root
        Precondition:
        BST is *non-empty*"""
        if self._left.is_empty() and self._right.is_empty():
            self._root = None
            self._left = None
            self._right = None
        elif self._left.is_empty():
            #promote the right tree
            self._root, self._left, self._right = \
            self._right._root, self._right._left, self._right._right
        elif self._right.is_empty():
            #promote the left tree
            self._root, self._left, self._right = \
            self._left._root, self._left._left, self._left._right

        else:
            self._root = self._left.extract_max()


    def extract_max(self) -> object:
        """Remove and return the largest item in this BST.

        The maximum is the rightmost node, found by following _right until the
        right subtree is empty. That node is replaced by its left subtree, so the
        BST property is preserved.

        Precondition:
         - this BST is *non-empty*
        """
        if self._right.is_empty():
            max = self._root
            self._root, self._left, self._right = \
            self._left._root, self._left._left, self._left._right
            return max
        else:
            max = self._right.extract_max()
            return max


    def append(self, value: int) -> None:
        """Insert <value> into this BST, keeping the BST property.

        If this BST is empty, <value> becomes the root. Otherwise <value> is
        inserted into the left subtree if it is <= the root, or into the right
        subtree if it is greater than the root. Duplicates are allowed.
        """

        if self.is_empty():
            self._root = value
            self._left = BinarySearchTree(None)
            self._right = BinarySearchTree(None)
        else:
            assert self._root is not None
            if self._root >= value:
                self._left.append(value)

            else:
                self._right.append(value)
