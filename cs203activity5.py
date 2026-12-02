#part a
total = 100  

def outer_function():
    total = 10  
    print(f"Outer (before inner): {total}")

    def inner_function():
        nonlocal total  
        total += 5
        print(f"Inner: {total}")

    inner_function()
    print(f"Outer (after inner): {total}")


#part b
outer_function()
print(f"Global: {total}")

def compose(f, g):
    def composed(x):
        return f(g(x))
    return composed

# Example usage:
def add5(x):
    return x + 5

def double(x):
    return x * 2

result = compose(add5, double)(3)
print(result)


#part c
def make_counter(start, step):
    current = start
    
    def counter():
        nonlocal current
        current += step
        return current
        
    return counter

c1 = make_counter(10, 5)
print(c1())  
print(c1())  

c2 = make_counter(0, 1)
print(c2()) 
print(c1())  

#part d
"""
    Each counter function returned by make_counter forms a closure that remembers 
    the state of its own enclosing variables (current and step) even after 
    make_counter has finished executing. Because every call to make_counter creates 
    a brand-new local execution frame and a separate variable binding in memory, 
    two counters maintain completely independent states and do not share data 
    with each other.
"""