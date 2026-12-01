# fibonacci_test.py - this file contains a test program that calculates the nth Fibonacci number using the interpreter
# where it initializes the variables n, a, & b and then uses a while loop to calculate the Fibonacci number iteratively
# and then prints the result. 

import sys
import os

sys.path.append(
    os.path.dirname(
        os.path.dirname(__file__)
    )
)

from ast_nodes import *
from interpreter import Interpreter

program = Sequence([

    Assignment("n", Number(10)),

    Assignment("a", Number(0)),

    Assignment("b", Number(1)),

    While(

        GreaterThan(
            Variable("n"),
            Number(0)
        ),

        Sequence([

            Assignment(
                "temp",
                Add(
                    Variable("a"),
                    Variable("b")
                )
            ),

            Assignment(
                "a",
                Variable("b")
            ),

            Assignment(
                "b",
                Variable("temp")
            ),

            Assignment(
                "n",
                Subtract(
                    Variable("n"),
                    Number(1)
                )
            )

        ])

    )

])

interpreter = Interpreter()

interpreter.evaluate(program)

print(interpreter.environment)

print(
    "Fibonacci =",
    interpreter.environment["a"]
)