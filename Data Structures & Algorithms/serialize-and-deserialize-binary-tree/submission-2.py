
class Codec:

    def serialize(self, root):
        if not root:
            return 'x'

        return str(root.val) + ',' + self.serialize(root.left) + ',' + self.serialize(root.right)

    def deserialize(self, data):
        values = iter(data.split(','))

        def build():
            val = next(values)

            if val == 'x':
                return None

            node = TreeNode(int(val))
            node.left = build()
            node.right = build()

            return node

        return build()
