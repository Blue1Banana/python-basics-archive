import sys
methods = [method for method in dir(sys) if callable(getattr(sys, method))]
print(methods)
