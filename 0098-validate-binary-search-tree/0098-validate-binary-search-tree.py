# Definition for a binary tree node.
class TreeNode(object):
    def __init__(self, val=0, left=None, right=None):
        self.val = val
        self.left = left
        self.right = right
class Solution(object):
    def isValidBST(self, root):
        def validbst(head, min, max):
            if head is None:
                return True
            if head.val <= min or head.val >= max:
                    return False
            return validbst(head.left, min, head.val) and validbst(head.right, head.val, max)
        
        return validbst(root, float("-inf"), float("inf"))
                