#!/usr/bin/env python3
"""min_span_tree - Minimum spanning tree (Kruskal + Prim)."""
import sys,heapq
class DSU:
    def __init__(s,n):s.p=list(range(n));s.r=[0]*n
    def find(s,x):
        while s.p[x]!=x:s.p[x]=s.p[s.p[x]];x=s.p[x]
        return x
    def union(s,a,b):
        a,b=s.find(a),s.find(b)
        if a==b:return False
        if s.r[a]<s.r[b]:a,b=b,a
        s.p[b]=a;
        if s.r[a]==s.r[b]:s.r[a]+=1
        return True
def kruskal(n,edges):
    edges.sort(key=lambda e:e[2]);d=DSU(n);mst=[];cost=0
    for u,v,w in edges:
        if d.union(u,v):mst.append((u,v,w));cost+=w
    return mst,cost
def prim(n,adj,start=0):
    visited=[False]*n;pq=[(0,start,-1)];mst=[];cost=0
    while pq:
        w,u,p=heapq.heappop(pq)
        if visited[u]:continue
        visited[u]=True;cost+=w
        if p>=0:mst.append((p,u,w))
        for v,ww in adj[u]:
            if not visited[v]:heapq.heappush(pq,(ww,v,u))
    return mst,cost
if __name__=="__main__":
    edges=[(0,1,4),(0,7,8),(1,2,8),(1,7,11),(2,3,7),(2,5,4),(2,8,2),(3,4,9),(3,5,14),(4,5,10),(5,6,2),(6,7,1),(6,8,6),(7,8,7)]
    mst,cost=kruskal(9,edges);print(f"Kruskal MST (cost={cost}):")
    for u,v,w in mst:print(f"  {u}—{v}: {w}")
