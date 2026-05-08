from stack import Stack


class Node:
    def __init__(self, value):
        self.value = value
        self.left = None
        self.right = None


class BinaryExpressionTree:
    def __init__(self, postfix_expression=""):
        self.root = None

        if postfix_expression:
            self.build_tree(postfix_expression)

    def build_tree(self, postfix_expression):
        stack = Stack()
        operators = {"+", "-", "*", "/"}

        tokens = postfix_expression.split()

        for token in tokens:
            if self._is_number(token):
                stack.push(Node(token))

            elif token in operators:
                new_node = Node(token)

                if stack.is_empty():
                    raise ValueError("Invalid expression: missing right operand")
                new_node.right = stack.pop()

                if stack.is_empty():
                    raise ValueError("Invalid expression: missing left operand")
                new_node.left = stack.pop()

                stack.push(new_node)

            else:
                raise ValueError(f"Unsupported token: {token}")

        if stack.is_empty():
            raise ValueError("Invalid expression: empty expression")

        self.root = stack.pop()

        if not stack.is_empty():
            raise ValueError("Invalid expression: unused tokens left on stack")

    def evaluate(self):
        return self._evaluate_tree(self.root)

    def _evaluate_tree(self, node):
        if node is None:
            raise ValueError("Tree is empty")

        if node.left is None and node.right is None:
            return float(node.value)

        left_value = self._evaluate_tree(node.left)
        right_value = self._evaluate_tree(node.right)

        if node.value == "+":
            return left_value + right_value
        elif node.value == "-":
            return left_value - right_value
        elif node.value == "*":
            return left_value * right_value
        elif node.value == "/":
            return left_value / right_value
        else:
            raise ValueError(f"Unknown operator: {node.value}")

    def inorder(self):
        return self._inorder(self.root).strip()

    def _inorder(self, node):
        if node is None:
            return ""

        if node.left is None and node.right is None:
            return node.value + " "

        return "(" + self._inorder(node.left) + node.value + " " + self._inorder(node.right) + ")"

    def postorder(self):
        return self._postorder(self.root).strip()

    def _postorder(self, node):
        if node is None:
            return ""

        return self._postorder(node.left) + self._postorder(node.right) + node.value + " "

    def _is_number(self, token):
        try:
            float(token)
            return True
        except ValueError:
            return False