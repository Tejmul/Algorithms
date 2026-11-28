import sys
input = sys.stdin.readline

from collections import deque


class Node:
    def __init__(self, name, parent):
        self.name = name
        self.parent = parent
        self.isLocked = False
        self.lockedBy = -1
        self.lockedDescendants = set()   # locked nodes inside my subtree


class Tree:
    def __init__(self, nodes, m):
        n = len(nodes)
        self.nodeMap = {}
        self.root = Node(nodes[0], None)
        self.nodeMap[nodes[0]] = self.root

        # Names come in level order: each new node becomes a child of
        # the oldest node that still has room for children.
        q = deque([self.root])
        index = 1
        while q and index < n:
            curr = q.popleft()
            for i in range(m):
                if index >= n:
                    break
                child = Node(nodes[index], curr)
                self.nodeMap[nodes[index]] = child
                q.append(child)
                index += 1

    def lock(self, name, id):
        node = self.nodeMap[name]

        # The node, or something below it, is already locked.
        if node.isLocked or len(node.lockedDescendants) > 0:
            return False

        # Something above it is locked.
        curr = node.parent
        while curr:
            if curr.isLocked:
                return False
            curr = curr.parent

        # Tell every ancestor that this node is now locked.
        curr = node.parent
        while curr:
            curr.lockedDescendants.add(node)
            curr = curr.parent

        node.isLocked = True
        node.lockedBy = id
        return True

    def unlock(self, name, id):
        node = self.nodeMap[name]

        # Must be locked, and locked by this same user.
        if not node.isLocked or node.lockedBy != id:
            return False

        # Tell every ancestor that this node is no longer locked.
        curr = node.parent
        while curr:
            curr.lockedDescendants.discard(node)
            curr = curr.parent

        node.isLocked = False
        node.lockedBy = -1
        return True

    def upgrade(self, name, id):
        node = self.nodeMap[name]

        # Must be unlocked and have at least one locked descendant.
        if node.isLocked or len(node.lockedDescendants) == 0:
            return False

        # Every locked descendant must belong to this user.
        for desc in node.lockedDescendants:
            if desc.lockedBy != id:
                return False

        # No ancestor may be locked.
        curr = node.parent
        while curr:
            if curr.isLocked:
                return False
            curr = curr.parent

        # All checks passed: unlock the descendants, then lock this node.
        descendants = list(node.lockedDescendants)   # copy: unlock() edits the set
        for desc in descendants:
            self.unlock(desc.name, id)

        self.lock(name, id)
        return True


n = int(input())
m = int(input())
q = int(input())

nodes = []
for i in range(n):
    nodes.append(input().strip())

tree = Tree(nodes, m)

answers = []
for i in range(q):
    type, name, id = input().split()
    type = int(type)
    id = int(id)

    result = False
    if type == 1:
        result = tree.lock(name, id)
    elif type == 2:
        result = tree.unlock(name, id)
    elif type == 3:
        result = tree.upgrade(name, id)

    answers.append("true" if result else "false")

print("\n".join(answers))
