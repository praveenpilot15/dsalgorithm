# Definition for a binary tree node.
# class TreeNode(object):
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution(object):
    def closestValue(self, root, target):
        arr=[]
        def inorder(root):
            if root is None:
                return
            inorder(root.left)
            arr.append(root.val)
            inorder(root.right)
        inorder(root)
        if len(arr)==1:#if list has only 1 element 
            return arr[0]
        lb=0
        ub=len(arr)-1
        while (lb<=ub):
            mid=(lb+ub)//2
            if arr[mid]==target:
                return arr[mid]
            elif target>arr[mid]:
                lb=mid+1
            else:
                ub=mid-1
        if lb>=len(arr):#if target is larger than every element in list return last element so arr[-1]
            return arr[-1]
        if ub<0:#if target is smaller than the every element in list return 1st element
            return arr[0]     
        if abs(arr[lb]-target)<abs(arr[ub]-target):#calculate distance and return smaller distance ,closer value
            return arr[lb]
        else:
            return arr[ub]
