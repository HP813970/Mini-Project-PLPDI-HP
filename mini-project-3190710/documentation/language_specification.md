# OOP-IMP Language Specification

## Overview

OOP-IMP is an object-oriented extension of the IMP programming language. The language combines traditional imperative programming constructs such as variables, arithmetic expressions, conditional statements and loops with object-oriented concepts including classes, objects, fields and methods and the language uses an Abstract Syntax Tree (AST), a parser and an interpreter written in Python

## Design Goals

The primary goals of OOP-IMP are:

- Preserve the simplicity of the IMP language
- Support procedural and imperative programming constructs
- Introduce object-oriented programming features
- Demonstrate interpreter and language implementation techniques
- Provide a language capable of expressing non-trivial algorithms such as factorial and Fibonacci calculations

## Data Types

OOP-IMP currently supports the listed data types:

- Integer values
- Boolean values
- Objects

Examples:

23, 7

True, False

new Counter

## Language Syntax

### Variables

Variables are used to store and retrieve values

Example:

x := 5

### Arithmetic Expressions

Arithmetic operations supported listed below:

x + y

x - y

x * y

x / y

### Comparison Expressions

Comparison operators supported listed below:

x > y

x >= y

x < y

x <= y

x == y

x != y

### Assignment Statements

Values can be assigned to variables using the assignment operator:

x := 10

### Statement Sequences

Multiple statements can be executed sequentially using semicolons:

x := 5;
y := 10;
z := x + y;

### If Statements

Conditional execution is supported using if-then-else expressions:

if condition then statement else statement

Example:

if x > 5 then y := 1 else y := 0

### While Statements

Iteration is supported using while loops:

while condition do statement

Example:

while x > 0 do x := x - 1

## Object-Oriented Features

### Object Creation

Objects are created using the new keyword:

c := new Counter

### Field Access

Object fields can be accessed using dot notation:

c.value

### Method Invocation

Object methods can be called using dot notation followed by brackets:

c.increment()

### Class Structure

Classes consist of a class name, a collection of fields and a collection of methods and objects are created from class definitions and maintain their own internal state

## Execution Model

Programs written in OOP-IMP are processed in three stages:

1. Parsing
2. Abstract Syntax Tree (AST) Construction
3. Interpretation

Program execution follows the process:

1. Source Program
2. Parser
3. Abstract Syntax Tree
4. Interpreter
5. Program Result

## Example Programs

The language has been used to implement these example programs:

- Addition
- Half
- Factorial
- Fibonacci
- Counter Object Demonstration

## Current Limitations

- Supports integer arithmetic only
- Does not support inheritance
- Does not support method parameters
- Does not support garbage collection
- Uses a simplified parser implementation
- Supports a limited object-oriented feature set intended for educational purposes
