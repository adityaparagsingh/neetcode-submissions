# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Codec:
    
    # Encodes a tree to a single string.
    def serialize(self, root: Optional[TreeNode]) -> str:
        if not root:
            return 'x'
        return root.val,self.serialize(root.left),self.serialize(root.right)
        # return ','.join([str(root.val), self.serialize(root.left), self.serialize(root.right)])
        
    # Decodes your encoded data to tree.
    def deserialize(self, data: str) -> Optional[TreeNode]:
        self.data = data
        if self.data[0]=='x':
            return None
        node = TreeNode(data[0])
        node.left = self.deserialize(data[1])
        node.right = self.deserialize(data[2])
        # node = TreeNode(self.data[:self.data.find(',')]) 
        # node.left = self.deserialize(self.data[self.data.find(',')+1:])
        # node.right = self.deserialize(self.data[self.data.find(',')+1:])
        return node
