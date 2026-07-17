from scipy import signal
from sympy.solvers import solve
from sympy import Symbol
import numpy

sys = signal.lti([1,1], [1 / 5, 1])
print(sys.zeros)
print(sys.poles)