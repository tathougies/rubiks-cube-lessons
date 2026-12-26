"""Verify Lesson 2 turn conventions with uniquely labeled facelets.

Coordinates: x right, y up, z front. A clockwise quarter turn as viewed
from outside a named face is a negative right-hand rotation about its normal.
Each sticker retains its identity, so equality includes orientation.
"""
from itertools import product

NORMAL = dict(R=(1,0,0), L=(-1,0,0), U=(0,1,0), D=(0,-1,0), F=(0,0,1), B=(0,0,-1))
def dot(a,b):
    return sum(x*y for x,y in zip(a,b))
def cross(a,b):
    return (a[1]*b[2]-a[2]*b[1], a[2]*b[0]-a[0]*b[2], a[0]*b[1]-a[1]*b[0])
def clockwise(v,n):
    return tuple(dot(v,n)*a-b for a,b in zip(n,cross(n,v)))
def quarter(state, face):
    n=NORMAL[face]
    return {label:(clockwise(p,n),clockwise(s,n)) if dot(p,n)==1 else (p,s)
            for label,(p,s) in state.items()}
def run(state, moves):
    for move in moves.split():
        for _ in range({"":1,"'":3,"2":2}[move[1:]]):
            state=quarter(state,move[0])
    return state
solved={(p,n):(p,n) for p in product(range(-1,2),repeat=3)
        for n in NORMAL.values() if dot(p,n)==1}
assert len(solved)==54
# Viewed directly at F, upper-left moves upper-right and so on.
mark=((-1,1,1),NORMAL["F"])
assert [run(solved," ".join(["F"]*i))[mark][0] for i in range(5)]==[
    (-1,1,1),(1,1,1),(1,-1,1),(-1,-1,1),(-1,1,1)]
for state in (solved, run(solved,"R U F2 D' L B2")):
    for face in NORMAL:
        assert run(state," ".join([face]*4))==state
        assert run(state,f"{face} {face}'")==state
        assert run(state,f"{face}2 {face}2")==state
    assert run(state,"F F' U2 U2")==state
    assert run(state,"B B'")==state
print("Lesson 2 facelet rotation and return-to-start tests passed.")
