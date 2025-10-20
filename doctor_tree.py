class DoctorNode:
    def __init__(self, value, name=None):
        self.value = value
        self.name = name
        self.left = None
        self.right = None


class DoctorTree:
    def __init__(self):
        self.root = None
    
    def insert(self, parent_name, employee_name, side, current_node=None):
        if self.root is None:
            print("Tree is empty.")
            return False
        
        if current_node is None:
            current_node = self.root

        if current_node.value == parent_name:
            if side == "left" and current_node.left is None:
                current_node.left = DoctorNode(employee_name)
                return True
            elif side == "right" and current_node.right is None:
                current_node.right = DoctorNode(employee_name)
                return True
            else:
                print("No more sides available")
                return False
            
        if current_node.left:
            if self.insert(parent_name, employee_name, side, current_node.left):
                return True
        if current_node.right:
            if self.insert(parent_name, employee_name, side, current_node.right):
                return True
        return False
        
    def preorder(self, node):
        if node is None:
            return []
        result = [node.value]
        result += self.preorder(node.left)
        result += self.preorder(node.right)
        return result
    
    def inorder(self, node):
        if node is None:
            return []
        result = []
        result += self.preorder(node.left)
        result.append(node.value)
        result += self.preorder(node.right)

        return result
    
    def postorder(self, node):
        if node is None:
            return []
        result = []
        result += self.preorder(node.left)
        result += self.preorder(node.right)
        result.append(node.value)

        return result





tree = DoctorTree()
tree.root = DoctorNode("Dr. K")

tree.insert("Dr. K", "Dr. M", "right")
tree.insert("Dr. K", "Dr. P", "left")
tree.insert("Dr. K", "Dr. R", "right")
tree.insert("Dr. M", "Dr. L", "right")
tree.insert("Dr. M", "Dr. T", "left")
tree.insert("Dr. P", "Dr. O", "right")
tree.insert("Dr. P", "Dr. B", "left")


print(tree.preorder(tree.root))
print(tree.inorder(tree.root))
print(tree.postorder(tree.root))



# A tree is best suited for a doctor structure like this one because it follows a hierchy system. Each branch could be a different level of
# authority within the hospital or office they are working in. The different branches serve as a supervisor or the boss to the node below it, 
# with the root being the lead or boss over all of the employees. A tree is good at keeping everything organized and can serve as a good option
# for fast lookups and inserting new employees without having to mess up the remaining nodes around it. To be completely honest, I wasn't sure 
# when an engineer would use the different orders, so I had to look up examples to understand better. The first one, preorder, is what I understood
# the most. I feel a engineer would use this to simply print the hierchy out in desceding order to show which supervisor is in charge of what
# employee. I read that inorder is primarily used for finding things in ascending order. I feel an engineer could use this information in asceding
# order if they needed to put ID's or employee numbers in order. Lastly, postoder visits the child(ren) node first and then the parent. This could
# be useful if you needed to undo or delete an employee. A heap would be beneficial for something like an emergency intake because the most urgent 
# patients go first. Even when new patients are added, it still takes the most urgent ones first which is necessary in an emergency room environment.
# 