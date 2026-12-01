# interpreter.py - this file contains the 
# Interpreter class which is responsible for 
# evaluating the AST nodes and executing the program 
# and also maintains the environment and class definitions


# import the AST node classes from ast_nodes.py

from ast_nodes import (
    Number,
    Add,
    Subtract,
    Multiply,
    Divide,
    Variable,
    Assignment,
    Sequence,
    Equal,
    NotEqual,
    LessThan,
    GreaterThan,
    LessEqual,
    GreaterEqual,
    Boolean,
    If,
    While,
    ClassDefinition,
    NewObject,
    GetField,
    SetField,
    MethodCall
)

# Interpreter class - responsible for evaluating the AST nodes and executing the program

class Interpreter:

    # Initialises the interpreter with an empty environment and class definitions

    def __init__(self):
        self.environment = {}
        self.classes = {}

    # Evaluates the given AST node and returns the result

    def evaluate(self, node):


        # Evaluates a Number node and returns its value

        if isinstance(node, Number):
            return node.value

        # Evaluates an Add node and returns the sum of its left and right operands

        if isinstance(node, Add):
            return (
                self.evaluate(node.left)
                + self.evaluate(node.right)
            )

        # Evaluates a Subtract node and returns the difference of its left and right operands

        if isinstance(node, Subtract):
            return (
                self.evaluate(node.left)
                - self.evaluate(node.right)
            )

        # Evaluates a Multiply node and returns the product of its left and right operands

        if isinstance(node, Multiply):
            return (
                self.evaluate(node.left)
                * self.evaluate(node.right)
            )

        # Evaluates a Divide node and returns the quotient of its left and right operands

        if isinstance(node, Divide):
            return (
                self.evaluate(node.left)
                // self.evaluate(node.right)
            )

        # Evaluates a Variable node and returns its value from the environment

        if isinstance(node, Variable):

            if node.name not in self.environment:
                raise Exception(
                    f"Undefined variable: {node.name}"
                )

            return self.environment[node.name]

        # Evaluates an Assignment node and assigns the evaluated value to the variable in the environment

        if isinstance(node, Assignment):

            value = self.evaluate(node.value)

            self.environment[node.name] = value

            return value

        # Evaluates a Sequence node by evaluating each statement in order and returning the result of the last statement

        if isinstance(node, Sequence):

            result = None

            for statement in node.statements:
                result = self.evaluate(statement)

            return result

        # Evaluates an Equal node and returns whether its left and right operands are equal

        if isinstance(node, Equal):
            return (
                self.evaluate(node.left)
                == self.evaluate(node.right)
            )

        # Evaluates a NotEqual node and returns whether its left and right operands are not equal

        if isinstance(node, NotEqual):
            return (
                self.evaluate(node.left)
                != self.evaluate(node.right)
            )

        # Evaluates a LessThan node and returns whether its left operand is less than its right operand

        if isinstance(node, LessThan):
            return (
                self.evaluate(node.left)
                < self.evaluate(node.right)
            )

        # Evaluates a GreaterThan node and returns whether its left operand is greater than its right operand

        if isinstance(node, GreaterThan):
            return (
                self.evaluate(node.left)
                > self.evaluate(node.right)
            )

        # Evaluates a LessEqual node and returns whether its left operand is less than or equal to its right operand

        if isinstance(node, LessEqual):
            return (
                self.evaluate(node.left)
                <= self.evaluate(node.right)
            )

        # Evaluates a GreaterEqual node and returns whether its left operand is greater than or equal to its right operand

        if isinstance(node, GreaterEqual):
            return (
                self.evaluate(node.left)
                >= self.evaluate(node.right)
            )

        # Evaluates a Boolean node and returns its value

        if isinstance(node, Boolean):
            return node.value

        # Evaluates an If node and executes the then_branch if the condition is true, otherwise executes the else_branch

        if isinstance(node, If):

            condition_result = self.evaluate(
                node.condition
            )

            if condition_result:
                return self.evaluate(
                    node.then_branch
                )
            else:
                return self.evaluate(
                    node.else_branch
                )

        # Evaluates a While node and repeatedly executes the body while the condition is true

        if isinstance(node, While):

            while self.evaluate(node.condition):

                self.evaluate(node.body)

            return None

        # Evaluates a ClassDefinition node and stores the class information

        if isinstance(node, ClassDefinition):

            self.classes[node.name] = {

                "fields": node.fields,

                "methods": node.methods

            }

            return None

        # Evaluates a NewObject node and creates a new object of the specified class with default field values

        if isinstance(node, NewObject):

            if node.class_name not in self.classes:
                raise Exception(
                    f"Unknown class: {node.class_name}"
                )

            class_info = self.classes[node.class_name]

            obj = {
                "__class__": node.class_name
            }

            for field in class_info["fields"]:
                obj[field] = 0

            return obj

        # Evaluates a GetField node and retrieves the value of the specified field from the object

        if isinstance(node, GetField):

            if node.object_name == "self":
                obj = self.environment["self"]
            else:
                obj = self.environment[node.object_name]

            return obj[node.field_name]

        # Evaluates a SetField node and sets the value of the specified field in the object

        if isinstance(node, SetField):

            if node.object_name == "self":
                obj = self.environment["self"]
            else:
                obj = self.environment[node.object_name]

            value = self.evaluate(node.value)

            obj[node.field_name] = value

            return value

        # Evaluates a MethodCall node and executes the specified method on the object
        
        if isinstance(node, MethodCall):

            obj = self.environment[node.object_name]

            class_name = obj["__class__"]

            class_info = self.classes[class_name]

            method_body = class_info["methods"][
                node.method_name
            ]

            previous_self = self.environment.get("self")

            self.environment["self"] = obj

            result = self.evaluate(method_body)

            if previous_self is None:
                del self.environment["self"]
            else:
                self.environment["self"] = previous_self

            return result
        
        
        raise Exception("Unknown node")

    