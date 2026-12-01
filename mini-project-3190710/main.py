# main.py - this file serves as the entry point for the interpreter 
# where it reads a program file, parses it into an AST and then 
# evaluates the AST using the Interpreter class. This file will only
# be used for test addition.imp and half.imp files 

# imports the ast nodes, parser and interpreter classes
from ast import *
from parser import Parser
from interpreter import Interpreter

# Prompts the user to enter the name of the program file to be interpreted
filename = input("Enter program file: ")

with open(f"examples/{filename}", "r") as file:
    source_code = file.read()

parser = Parser()
program = parser.parse(source_code)

interpreter = Interpreter()

result = interpreter.evaluate(program)

print("Result:", result)
print("Environment:", interpreter.environment)