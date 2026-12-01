import sys
import os

sys.path.append(
    os.path.dirname(
        os.path.dirname(__file__)
    )
)

from ast_nodes import *
from interpreter import Interpreter

interpreter = Interpreter()

interpreter.classes["Counter"] = {

    "fields": ["value"],

    "methods": {

        "increment":

            SetField(

                "self",

                "value",

                Add(
                    GetField(
                        "self",
                        "value"
                    ),

                    Number(1)
                )
            )
    }
}

program = Sequence([

    Assignment(
        "c",
        NewObject("Counter")
    ),

    MethodCall(
        "c",
        "increment"
    ),

    MethodCall(
        "c",
        "increment"
    ),

    MethodCall(
        "c",
        "increment"
    )

])

interpreter.evaluate(program)

print(interpreter.environment)
