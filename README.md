# ADT Practice

Python implementations of common **Abstract Data Types (ADTs)**, written for practice as part of a coding apprenticeship. Each class has docstrings describing its behaviour and its representation invariants.

## Data structures

| File | ADT | Ordering | Backed by |
|------|-----|----------|-----------|
| `Stack.py` | `Stack` | LIFO (last in, first out) | Python list (top = `_items[-1]`) |
| `Queue.py` | `Queue` | FIFO (first in, first out) | Python list (front = `_items[-1]`) |
| `LinkedList.py` | `LinkedList`, `_Node` | Insertion order | Chain of linked nodes |
| `BinarySearchTree.py` | `BinarySearchTree` | Sorted (left ≤ root ≤ right) | Recursive subtrees |

### Stack
`push`, `pop`, `is_empty`, `len()`, `in`, `str()`

### Queue
`enqueue`, `dequeue`, `is_empty`, `len()`, `in`, `str()`

### LinkedList
`append`, `remove`, `get_index`, `is_empty`, `len()`, `in`, `str()`

### BinarySearchTree
`append` (insert), `delete`, `delete_root`, `extract_max`, `is_empty`, `in`

## Usage

Requires Python 3.10+ (developed on 3.14).

```python
from Stack import Stack
from Queue import Queue
from BinarySearchTree import BinarySearchTree

s = Stack()
s.push(1)
s.push(2)
s.pop()        # 2

q = Queue()
q.enqueue(1)
q.enqueue(2)
q.dequeue()    # 1

bst = BinarySearchTree(5)
bst.append(3)
bst.append(8)
3 in bst       # True
```

`Queue.py` also has a small demo you can run directly:

```bash
python3 Queue.py
```

## Known issues / to fix

This is a work in progress. Known bugs:

- **LinkedList.py**
  - `from __future__ import annotations` must be the first line of the file (currently a `SyntaxError`).
  - `remove` compares nodes to the item instead of `node.item`, so it never removes anything.
  - `get_index` never advances `cur` (infinite loop), and its final `if` condition is inverted.
- **Stack.py**
  - `__str__` never increments `i` (infinite loop).
  - `is_empty` compares the list to `None`, so it always returns `False`.
  - The `items=[]` default argument is shared between instances.
- **Queue.py**
  - The `items=[]` default argument is shared between instances.
  - `enqueue` uses `insert(0, ...)`, which is O(n).
