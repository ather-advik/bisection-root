from __future__ import annotations

def solve(f,lo,hi,tol=1e-10,max_iter=200):
    if lo>=hi or tol<=0 or max_iter<1 or f(lo)*f(hi)>0: raise ValueError("root must be bracketed")
    for _ in range(max_iter):
        mid=(lo+hi)/2; fm=f(mid)
        if abs(fm)<=tol or (hi-lo)/2<=tol: return mid
        if f(lo)*fm<=0: hi=mid
        else: lo=mid
    return (lo+hi)/2
