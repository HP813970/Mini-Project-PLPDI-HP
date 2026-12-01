# ast_nodes.py - this file defines the AST node classes for the parser 
# and the AST node classes represent the structure of the parsed code 
# and are used to build the abstract syntax tree


# AST node classes - Arithmetic expressions

class Number:
    def __init__(self, value):
        self.value = value

class Add:
    def __init__(self, left, right):
        self.left = left
        self.right = right

class Subtract:
    def __init__(self, left, right):
        self.left = left
        self.right = right


class Multiply:
    def __init__(self, left, right):
        self.left = left
        self.right = right


class Divide:
    def __init__(self, left, right):
        self.left = left
        self.right = right


# AST node classes - Comparison expressions

class Variable:
    def __init__(self, name):
        self.name = name


class Assignment:
    def __init__(self, name, value):
        self.name = name
        self.value = value

class Sequence:
    def __init__(self, statements):
        self.statements = statements

class Equal:
    def __init__(self, left, right):
        self.left = left
        self.right = right


class NotEqual:
    def __init__(self, left, right):
        self.left = left
        self.right = right


class LessThan:
    def __init__(self, left, right):
        self.left = left
        self.right = right


class GreaterThan:
    def __init__(self, left, right):
        self.left = left
        self.right = right


class LessEqual:
    def __init__(self, left, right):
        self.left = left
        self.right = right


class GreaterEqual:
    def __init__(self, left, right):
        self.left = left
        self.right = right


# AST node classes - Boolean expressions

class Boolean:
    def __init__(self, value):
        self.value = value


# AST node classes - Control flow constructs

class If:
    def __init__(self, condition, then_branch, else_branch):
        self.condition = condition
        self.then_branch = then_branch
        self.else_branch = else_branch

class While:
    def __init__(self, condition, body):
        self.condition = condition
        self.body = body


# AST node classes - Object-oriented programming constructs

class ClassDefinition:
    def __init__(self, name, fields, methods):
        self.name = name
        self.fields = fields
        self.methods = methods

class NewObject:
    def __init__(self, class_name):
        self.class_name = class_name

class GetField:
    def __init__(self, object_name, field_name):
        self.object_name = object_name
        self.field_name = field_name


class SetField:
    def __init__(self, object_name, field_name, value):
        self.object_name = object_name
        self.field_name = field_name
        self.value = value

class MethodCall:
    def __init__(self, object_name, method_name):
        self.object_name = object_name
        self.method_name = method_name