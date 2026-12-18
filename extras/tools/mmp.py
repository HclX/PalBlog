# mmp.py X0 Y0 X1 Y1: BFS path over the stitched minimap mm_165.json ('*' = never stood on). Why (s84): step-2 dfs missed a whole south area; mm BFS found it.
import json,sys
G={tuple(map(int,k.split(','))):v for k,v in json.load(open(__import__('os').path.dirname(__import__('os').path.abspath(__file__))+'/mm_165.json')).items()}
S=set(map(tuple,json.load(open(__import__('os').path.dirname(__import__('os').path.abspath(__file__))+'/maps/seen_165.json'))))|set(map(tuple,json.load(open(__import__('os').path.dirname(__import__('os').path.abspath(__file__))+'/maps/seen_165.json'))))
import os
BAD=set(tuple(map(int,l.split(','))) for l in open(''+os.path.dirname(os.path.abspath(__file__))+'/mm_bad.txt').read().split()) if os.path.exists(''+os.path.dirname(os.path.abspath(__file__))+'/mm_bad.txt') else set()
for b in BAD: G[b]='#'
N=((16,8),(16,-8),(-16,8),(-16,-8))
s=tuple(map(int,sys.argv[1:3]));g=tuple(map(int,sys.argv[3:5]))
prev={s:None};q=[s]
for c in q:
  if c==g:break
  for dx,dy in N:
    n=(c[0]+dx,c[1]+dy)
    if G.get(n)=='.' and n not in prev: prev[n]=c;q.append(n)
p=[];c=g
while c: p.append(c);c=prev.get(c)
p=p[::-1];print(len(p));print(' '.join(f"{x},{y}{'' if (x,y) in S else '*'}" for x,y in p))
