import os
I=os.environ.get('MAKEFUN_INPUT_DIR','/input');O=os.environ.get('MAKEFUN_OUTPUT_DIR','/output')
def cc(cells):
 o=[];r=0
 for c in cells:
  if c==1:r+=1
  elif r>0:o.append(r);r=0
 if r>0:o.append(r)
 return o
def sl(cells,clue):
 L=len(cells)
 # Simple: if clue is empty, all empty
 if not clue:
  return [2]*L
 # If single block equals line length, all filled
 if len(clue)==1 and clue[0]==L:
  return [1]*L
 # Basic propagation: fill cells that must be filled based on clue
 res=cells[:]
 # Try each possible starting position for the first block
 if clue:
  bl=clue[0]
  # Cells that must be filled: intersection of all possible placements
  must_fill=[False]*L
  must_empty=[False]*L
  # Simple heuristic: if block is large, middle cells must be filled
  if bl>L//2:
   for i in range(bl-(L-bl), L-bl):
    if i>=0 and i<L: must_fill[i]=True
   # Cells before first possible position and after last possible position must be empty
   for i in range(max(0,bl-(L-bl))): must_empty[i]=True
   for i in range(L-bl, L): must_empty[i]=True
 for i in range(L):
  if cells[i]==0:
   if must_fill[i]: res[i]=1
   elif must_empty[i]: res[i]=2
 return res if any(res[i]!=cells[i] for i in range(L)) else None
def solve(W,H,rc,cc_):
 g=[0]*(W*H)
 prog=True
 it=0
 while prog and it<100:
  prog=False;it+=1
  for y in range(H):
   r=sl(g[y*W:(y+1)*W],rc[y])
   if r:
    for x in range(W):
     if g[y*W+x]!=r[x]:g[y*W+x]=r[x];prog=True
  for x in range(W):
   col=[g[y*W+x] for y in range(H)]
   r=sl(col,cc_[x])
   if r:
    for y in range(H):
     if g[y*W+x]!=r[y]:g[y*W+x]=r[y];prog=True
 lines=[]
 for y in range(H):
  lines.append(''.join('#' if g[y*W+x]==1 else '.' for x in range(W)))
 return lines
for id in sorted(os.listdir(I)):
 t=open(os.path.join(I,id,'puzzle.txt')).read().replace(chr(13),chr(10)).split(chr(10))
 t=[l for l in t if l.strip()]
 W,H=map(int,t[0].split())
 rc=[l.split() if l.strip()!='0' else [] for l in t[1:1+H]]
 cc_=[l.split() if l.strip()!='0' else [] for l in t[1+H:1+H+W]]
 rc=[[int(x) for x in r] for r in rc]
 cc_=[[int(x) for x in r] for r in cc_]
 lines=solve(W,H,rc,cc_)
 os.makedirs(os.path.join(O,id),exist_ok=True)
 open(os.path.join(O,id,'solution.txt'),'w').write(chr(10).join(lines)+chr(10))
print('done')
