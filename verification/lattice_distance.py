"""Compare six grouped moves with direct shortest paths after the boundary cap."""
from itertools import product, permutations
def verify(n):
    vertices=list(product(range(n+1),repeat=3))
    def upper(pt):
        i,j,k=pt
        return min(i*j,i*k,j*k,n*n-n*(i+j+k)+i*j+i*k+j*k)
    def lower(pt):
        i,j,k=pt
        return max(0,k*(i+j-n),i*(j+k-n),j*(i+k-n))
    def step(pt,axis,change):
        a,b=pt[:axis]+pt[axis+1:]
        return change*(min(a,b) if change>0 else max(0,a+b-n))
    edges=[]
    for v in vertices:
        for j in range(3):
            if v[j]<n:
                z=v[:j]+(v[j]+1,)+v[j+1:]
                edges.extend([(v,z,step(v,j,1)),(z,v,step(z,j,-1))])
    corners=0
    witness=None
    subsets={}
    for p in vertices:
        if lower(p)==upper(p):continue
        d=dict.fromkeys(vertices,float('inf'))
        d[p]=0
        for _ in range(len(vertices)):
            changed=False
            for a,b,w in edges:
                if d[a]+w<d[b]:
                    d[b]=d[a]+w
                    changed=True
            if not changed:break
        else: raise AssertionError('negative cycle')
        for x in vertices:
            options=[]
            for order in permutations(range(3)):
                v=p;s=0
                for j in order:
                    s+=step(v,j,x[j]-v[j])
                    v=v[:j]+(x[j],)+v[j+1:]
                options.append(s)
            six=min(options)
            if six!=d[x] and witness is None:
                witness=(p,x,d[x],six,upper(x))
            for h in range(lower(p),upper(p)):
                assert min(upper(x),h+six)==min(upper(x),h+d[x])
                corners+=1
    print('order',n,'cap-entry comparisons',corners,'first uncapped discrepancy',witness)
for n in range(2,6):verify(n)
