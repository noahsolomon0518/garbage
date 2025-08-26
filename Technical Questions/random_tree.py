

from random import choice


def binary_tree_insert(root, value):
    if(value < root.value and root.left == None):
        root.left = TreeNode(value)
        root.left.parent = root
        return root.left
    
    if(value < root.value and root.left):
        return binary_tree_insert(root.left, value)

    if(value > root.value and root.right):
        return binary_tree_insert(root.right, value)

    if(value > root.value and root.right == None):
        root.right = TreeNode(value)
        root.right.parent = root
        return root.right
    
    if(value == root.value):
        return False
    




        


class TreeNode:
    def __init__(self, value):
        self.value = value
        self.left = None
        self.right = None




class RandomBinarySearchTree:
    """Has all traditional methods but also a method that returns random node."""
    def __init__(self):
        self.head = None
        self.all_nodes = []

    def insert(self, value):
        """Traverse down tree going left if value smaller, right if value is bigger. Also store node in list"""
        if(self.head == None):
            self.head = TreeNode(value)
            self.head.depth = 0
            return

        inserted = binary_tree_insert(self.head, value)
        if(inserted):
            self.all_nodes.append(inserted)
            inserted.depth = inserted.parent.depth + 1
            return inserted
        print("Duplicate value. Not added.")
        return False
            

        

    def find(self, value):
        """Traverse down tree -------. If find value then return it. If left or right as None then return False."""
        current_node = self.head
        while(current_node):
            if(current_node.value == value):
                return current_node
            if(value < current_node.value):
                current_node = current_node.left
            if(value > current_node.value):
                current_node = current_node.right
        return False

    def delete_node(self, value):
        """Find node. If not there then return False. Else set parent.left = node.right or node.left if right doesnt exist"""
        node = self.find(value)
        if(node == False):
            print("No node of requested value found. Nothing changed.")
            return False

        if(self.head == node):
            self.head = self.head.right or self.head.left
            self.head.parent = None
            

    def get_random_node(self):
        return choice(self.all_nodes).value

    def __str__(self):
        return str(self.head)


def path_with_sum(root, target_sum):
    valid_paths = []
    def path_with_sum_recurse(root, current_sum = 0, current_path = []):
        current_path = current_path.copy()
        current_sum = current_sum + root.value
        current_path.append(root.value)
        if(current_sum == target_sum):
            valid_paths.append(current_path)
        if(root.left):
            path_with_sum_recurse(root.left, current_sum, current_path)
            path_with_sum_recurse(root.left, 0, [])
        if(root.right):
            path_with_sum_recurse(root.right, current_sum, current_path)
            path_with_sum_recurse(root.right, 0, [])
    path_with_sum_recurse(root)
    return valid_paths


def path_with_sum_faster(root, target_sum):
    valid_paths = []
    def path_with_sum_recurse(root, current_sum = 0, current_path = []):
        current_path = current_path.copy()
        current_sum = current_sum + root.value
        current_path.append(root.value)
        if(current_sum == target_sum):
            valid_paths.append(current_path)
        if(root.left):
            path_with_sum_recurse(root.left, current_sum, current_path)
        if(root.right):
            path_with_sum_recurse(root.right, current_sum, current_path)
    def check_for_sub_path_with_sum(current_path, target_sum):
        for i in range(len(current_path)):
            pass


    path_with_sum_recurse(root)
    return valid_paths

if __name__ == "__main__":
    target = 0
    tree = TreeNode(40)
    tree.left = TreeNode(-40)
    tree.right = TreeNode(20)
    tree.left.left = TreeNode(20)
    tree.left.left.right = TreeNode(-20)
    tree.left.left.left = TreeNode(399)
    tree.right.left = TreeNode(-60)
    tree.right.right = TreeNode(409)
    print(path_with_sum(tree, target))
