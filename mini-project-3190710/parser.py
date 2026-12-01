# parser.py - this file defines the parser class which is used 
# for parsing the input text and constructing the corresponding 
# abstract syntax tree (AST) using the AST node classes defined in ast_nodes.py

# import the AST node classes from ast_nodes.py

from ast_nodes import *

# Parser class - used to parse the input text and build the AST

class Parser:

    # parse method - takes the input text and returns the corresponding AST

    def parse(self, text):

        text = text.strip()

        statements = [
            s.strip()
            for s in text.split(";")
            if s.strip()
        ]

        if len(statements) > 1:

            return Sequence(

                [
                    self.parse(statement)
                    for statement in statements
                ]

            )

        if text.startswith("new "):
            class_name = text[4:].strip()
            return NewObject(class_name)

        if "." in text and text.endswith("()"):
            
            object_name, method_name = text.split(".", 1)
            method_name = method_name.replace("()","")
            
            return MethodCall(
                object_name.strip(),
                method_name.strip()
            )

        if "." in text and "(" not in text:
            object_name, field_name = text.split(".", 1)
            
            return GetField(
                object_name.strip(),
                field_name.strip()
            )

        # parses if-else statements

        if text.startswith("if "):
            
            condition_part = text[3:]
            condition_text, remainder = condition_part.split(" then ", 1)
            then_text, else_text = remainder.split(" else ", 1)
            
            return If(
                self.parse(condition_text.strip()),
                self.parse(then_text.strip()),
                self.parse(else_text.strip())
            )

        # parses while loops

        if text.startswith("while "):
            
            condition_part = text[6:]
            condition_text, body_text = condition_part.split(" do ", 1)
            
            return While(
                self.parse(condition_text.strip()),
                self.parse(body_text.strip())
            )

        # parses variable assignments

        if ":=" in text:
            variable, value = text.split(":=")
            variable = variable.strip()
            value = value.replace(";", "").strip()
            
            return Assignment(
                variable,
                self.parse(value)
            )

        # parses field assignments

        if text.isalpha():
            return Variable(text)

        if text.isdigit():
            return Number(
                int(text)
            )

        # parses comparison expressions

        if "==" in text:
            left, right = text.split("==", 1)
            
            return Equal(
                self.parse(left.strip()),
                self.parse(right.strip())
            )

        if "!=" in text:
            left, right = text.split("!=", 1)
            
            return NotEqual(
                self.parse(left.strip()),
                self.parse(right.strip())
            )

        if ">=" in text:
            left, right = text.split(">=", 1)
            
            return GreaterEqual(
                self.parse(left.strip()),
                self.parse(right.strip())
            )

        if "<=" in text:
            left, right = text.split("<=", 1)
            
            return LessEqual(
                self.parse(left.strip()),
                self.parse(right.strip())
            )

        if ">" in text:
            left, right = text.split(">", 1)
            
            return GreaterThan(
                self.parse(left.strip()),
                self.parse(right.strip())
            )

        if "<" in text:
            left, right = text.split("<", 1)
            
            return LessThan(
                self.parse(left.strip()),
                self.parse(right.strip())
            )

        # parses arithmetic expressions

        if "-" in text:
            left, right = text.split("-", 1)
            
            return Subtract(
                self.parse(left.strip()),
                self.parse(right.strip())
            )

        if "*" in text:
            left, right = text.split("*", 1)
            
            return Multiply(
                self.parse(left.strip()),
                self.parse(right.strip())
            )

        if "/" in text:
            left, right = text.split("/", 1)
            
            return Divide(
                self.parse(left.strip()),
                self.parse(right.strip())
            )

        if "+" in text:
            left, right = text.split("+", 1)
            
            return Add(
                self.parse(left.strip()),
                self.parse(right.strip())
            )

        raise Exception(
            "Unable to parse input"
        )