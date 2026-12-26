"""Verified white-cross cases and diagrams, using the Lesson 2 facelet model.

Relative front may be any side; yellow remains up. U moves make room for
a new petal before a side turn, never moving already completed petals off U.
All diagrams mask irrelevant stickers, but displayed colors are from actual states.
"""
from pathlib import Path
from random import Random
from test_turns import NORMAL, solved, run, dot

U, D = NORMAL["U"], NORMAL["D"]
SIDES = ("F", "R", "B", "L")
WHITE = [k for k in solved if k[1] == D and sum(abs(x) for x in k[0]) == 2]
COLORS = dict(U="stYellow",D="stWhite",F="stGreen",R="stRed",B="stBlue",L="stOrange")
NORMAL_FACE = {n:f for f,n in NORMAL.items()}
def plus(a,b):
    return tuple(x+y for x,y in zip(a,b))
def color(label):
    return COLORS[NORMAL_FACE[label[1]]]
def petal(state,k):
    p,n=state[k]
    return n==U and p[1]==1
def free(state, side):
    """Return state after enough U turns to free the selected top edge."""
    for _ in range(4):
        if not any(petal(state,k) and state[k][0]==plus(U,NORMAL[side]) for k in WHITE):
            return state
        state=run(state,"U")
    raise AssertionError("No free petal slot")
def add_petal(state,k):
    p,n=state[k]
    if petal(state,k): return state
    if n==D:
        f=next(f for f in SIDES if dot(p,NORMAL[f])==1)
        return run(free(state,f),f+"2")
    f=NORMAL_FACE[n]
    assert f in SIDES
    if p[1]!=0:
        if p[1]==-1:
            state=free(state,f)
        state=run(state,f)
        p,n=state[k]
        assert p[1]==0 and n==NORMAL[f]
    r=SIDES[(SIDES.index(f)+1)%4]
    l=SIDES[(SIDES.index(f)-1)%4]
    if dot(p,NORMAL[r])==1:
        return run(free(state,r),r)
    assert dot(p,NORMAL[l])==1
    return run(free(state,l),l+"'")
def home(state,k):
    return all(state[label]==label for label in state if label[0]==k[0])
def daisy(state):
    for k in WHITE:
        before={j for j in WHITE if petal(state,j)}
        state=add_petal(state,k)
        assert all(petal(state,j) for j in before|{k})
    return state
def cross(state):
    for k in WHITE:
        f=next(f for f in SIDES if dot(k[0],NORMAL[f])==1)
        for _ in range(4):
            if state[k][0]==plus(U,NORMAL[f]): break
            state=run(state,"U")
        assert state[k]==(plus(U,NORMAL[f]),U)
        mate=next(j for j in state if j[0]==k[0] and j!=k)
        assert state[mate][1]==NORMAL[f]
        previous=[j for j in WHITE if home(state,j)]
        state=run(state,f+"2")
        assert home(state,k) and all(home(state,j) for j in previous)
    return state

def tests():
    rng=Random(3); covered=set()
    for _ in range(400):
        s=run(solved," ".join(rng.choice(SIDES+("U","D"))+rng.choice(("","'","2")) for _ in range(25)))
        for k in WHITE: covered.add(s[k])
        s=daisy(s); assert all(petal(s,k) for k in WHITE)
        s=cross(s); assert all(home(s,k) for k in WHITE)
    assert len(covered)==24, len(covered)
    print("White cross: 400 deterministic scrambles; all 24 oriented edge locations covered.")

# Draw face-on panels. The axes are those of an observer outside that face.
AXES={
 "F":((1,0,0),(0,1,0)), "R":((0,0,-1),(0,1,0)),
 "L":((0,0,1),(0,1,0)), "B":((-1,0,0),(0,1,0)),
 "U":((1,0,0),(0,0,-1)), "D":((1,0,0),(0,0,1))
}
def panel(state,face,origin=(0,0),target=None,tab=False):
    x0,y0=origin; n=NORMAL[face]; right,up=AXES[face]
    bypos={v:k for k,v in state.items()}
    lines=[]
    for i in range(3):
        for j in range(3):
            p=plus(n,plus(tuple((i-1)*x for x in right),tuple((j-1)*x for x in up)))
            label=bypos[p,n]
            visible=(i==j==1 or (target is not None and label[0]==target[0]) or
                     (tab and label in WHITE))
            c=color(label) if visible else "stGray"
            x,y=x0+i,y0+j
            lines.append(fr"\filldraw[fill={c},draw=cubeGray,rounded corners=.5pt] ({x+.035},{y+.035}) rectangle ({x+.965},{y+.965});")
            if target is not None and label==target:
                lines.append(fr"\node[font=\bfseries\small] at ({x+.5},{y+.5}){{W}};")
    if tab:
        for i,j in [(0,1),(2,1),(1,0),(1,2)]:
            p=plus(n,plus(tuple((i-1)*x for x in right),tuple((j-1)*x for x in up)))
            side=tuple(a-b for a,b in zip(p,n))
            k=bypos[p,n]; mate=bypos[p,side]
            c=color(mate) if k in WHITE else "stGray"
            x=x0+i+(i-1)*1.0;y=y0+j+(j-1)*1.0
            lines.append(fr"\filldraw[fill={c},draw=cubeGray] ({x+.16},{y+.16}) rectangle ({x+.84},{y+.84});")
            f=NORMAL_FACE[side]
            # matching center is indicated separately outside the side-sticker tab
            dx=i-1;dy=j-1
            cx=x+.5+dx*.7;cy=y+.5+dy*.7
            lines.append(fr"\filldraw[fill={COLORS[f]},draw=cubeGray,rounded corners=.7pt] ({cx-.22},{cy-.22}) rectangle ({cx+.22},{cy+.22});")
    return "\n".join(lines)
def diagram(name, *panels, scale=".72"):
    code=[fr"\newcommand{{\{name}}}{{\begin{{tikzpicture}}[scale={scale},baseline=(current bounding box.center)]"]
    for args in panels: code.append(panel(*args))
    code.append("\\end{tikzpicture}}")
    return "\n".join(code)
def generate():
    s=daisy(solved)
    assert all(petal(s,k) for k in WHITE)
    aligned=run(s,"U")
    # daisy(solved) applies one half-turn to every side; all mates align.
    assert all(s[k][0]==plus(U,tuple(k[0][i]-D[i] for i in range(3))) for k in WHITE)
    assert not any(aligned[k][0]==s[k][0] for k in WHITE)
    finished=cross(aligned)
    # Show a half turn only once matching the side sticker to its center.
    after=run(s,"F2")
    assert home(after,next(k for k in WHITE if k[0]==plus(D,NORMAL["F"])))
    r=run(solved,"R"); kr=next(k for k in WHITE if k[0]==plus(D,NORMAL["R"]))
    l=run(solved,"L'"); kl=next(k for k in WHITE if k[0]==plus(D,NORMAL["L"]))
    assert r[kr]==(plus(NORMAL["F"],NORMAL["R"]),NORMAL["F"])
    assert l[kl]==(plus(NORMAL["F"],NORMAL["L"]),NORMAL["F"])
    assert petal(run(r,"R"),kr) and petal(run(l,"L'"),kl)
    # Use reachable states for wrong-way top/bottom side examples:
    examples={}
    rng=Random(7)
    for _ in range(100):
        t=run(solved," ".join(rng.choice(SIDES+("U","D"))+rng.choice(("","'","2")) for _ in range(12)))
        for k in WHITE:
            if t[k]==(plus(U,NORMAL["F"]),NORMAL["F"]): examples["top"]=(t,k)
            if t[k]==(plus(D,NORMAL["F"]),NORMAL["F"]): examples["bottom"]=(t,k)
        if len(examples)==2: break
    assert len(examples)==2
    result=[diagram("daisyMixed",(aligned,"U",(0,0),None,True),scale=".66"),
            diagram("daisyAligned",(s,"U",(0,0),None,True),scale=".66"),
            diagram("crossFinished",(finished,"D",(0,0),None,True),scale=".66"),
            diagram("crossFirst",(after,"D",(0,0),None,True),scale=".66"),
            diagram("petalRight",(r,"F",(0,0),kr,False)),
            diagram("petalLeft",(l,"F",(0,0),kl,False))]
    for key,name in [("top","petalTop"),("bottom","petalBottom")]:
        t,k=examples[key]; result.append(diagram(name,(t,"F",(0,0),k,False)))
    target=next(k for k in WHITE if k[0]==plus(D,NORMAL["F"]))
    result.append(diagram("petalDown",(solved,"D",(0,0),target,False)))
    out=Path(__file__).resolve().parents[1]/"build"/"cross-diagrams.tex"
    out.parent.mkdir(exist_ok=True)
    out.write_text("% Generated by tools/cross.py; do not edit.\n"+"\n".join(result)+"\n")
if __name__=="__main__":
    import sys
    if "--generate" in sys.argv:
        generate()
    else:
        tests()
