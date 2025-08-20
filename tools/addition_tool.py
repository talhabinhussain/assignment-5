from agents import function_tool


@function_tool
def addition(a:int,b:int):
    """add two numbers"""
    print("addition tool called...")
    return f" after addition result is {a+b} "