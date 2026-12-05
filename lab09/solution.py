import numpy as np
from pprint import pprint


def make_hours():
    return np.arange(0.0, 22.0, 3)
    
    
    
def vector_report(values):
    return {
        "third": values[2],
        "last": values[-1],
        "middle": values[2:6].tolist(),
        "second": values[::2].tolist(),
        "reverse": values[::-1].tolist()
    }
    
    
def change_vector(values):
    val_copy = values.copy()
    val_copy[2:4] = 99
    val_copy[::2] = -1
    return val_copy    


def cap_above(values, limit):
    arr = values.copy()
    arr[arr > limit] = limit
    return arr
        
    
def celsius_to_fahrenheit(values):
    val_copy = values.copy()
    return val_copy * 9 / 5 + 32
    
    
vector = make_hours()    
new_vector = change_vector(vector)
pprint(make_hours())
pprint(vector_report(vector))
print(new_vector, vector)
print(cap_above(vector, 5))
print(celsius_to_fahrenheit(vector))