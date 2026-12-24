import argparse, json
from . import solve
p=argparse.ArgumentParser(description='Find a bracketed scalar root using bisection and an explicit iteration limit.')
p.add_argument("payload",help="JSON object of function inputs")
a=p.parse_args()
print(json.dumps(solve(**json.loads(a.payload)),indent=2))
