# factorial_test.py - this file serves as a test case for the interpreter
# this test case evaluates a program that calculates the factorial of a number 
# using a while loop and stores the result in the environment
# and prints the final environment and the calculated factorial value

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

    Assignment("n", Number(5)),

    Assignment("result", Number(1)),

    While(

        GreaterThan(
            Variable("n"),
            Number(0)
        ),

        Sequence([

            Assignment(
                "result",
                Multiply(
                    Variable("result"),
                    Variable("n")
                )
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
    "Factorial =",
    interpreter.environment["result"]
)