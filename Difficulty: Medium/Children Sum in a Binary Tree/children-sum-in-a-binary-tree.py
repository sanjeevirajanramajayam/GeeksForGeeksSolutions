'''
# Node Class:
class Node:
    def init(self,val):
        self.data = val
        self.left = None
        self.right = None
'''

class Solution:
    def isSumProperty(self, root):
        # code here
        def fn(node):
            if node == None:
                return None
            
            left = fn(node.left)
            right = fn(node.right)
            
            if left is False or right is False:
                return False
            
            if left is None and right is None:
                return node.data 
            leftVal = 0
            rightVal = 0
            if node.left:
                leftVal = node.left.data
            if node.right:
                rightVal = node.right.data
            if node.data != leftVal + rightVal:
                return False
            return True
        # print(fn(root))
        # return False
        return fn(root)