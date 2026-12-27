# bisection-root

Find a root of a continuous scalar function by repeatedly halving a sign-changing interval.

## Python API

```python
from bisection_root import solve
root = solve(function, lower, upper, tol=1e-10, max_iter=200)
```

The endpoint values must bracket a root (`f(lower) * f(upper) <= 0`). Iteration stops when the function magnitude or half-interval width is within `tol`, or returns the final midpoint after `max_iter` steps.

```python
from bisection_root import solve
root = solve(lambda x: x*x - 2, 1, 2)
print(root)  # approximately 1.41421356
```

Bisection requires a continuous function on the interval and converges more slowly than some methods, but preserves the bracket.

## Tests

```powershell
$env:PYTHONPATH = "src"
py -m unittest discover -s tests -v
```
