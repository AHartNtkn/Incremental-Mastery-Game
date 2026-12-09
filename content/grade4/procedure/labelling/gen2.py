import re
from gen import *
def place(t):
    h=head(t)
    # rename: '1 ten renamed as 10 ones: ...'
    if 'renamed as' in t: 
        return 'rename_down'
    m=re.match(r'^(.+?) = (.+?)$',h)
    if not m: return None
    L,R=m.group(1),m.group(2)
    lu,ru=unitcounts(L),unitcounts(R)
    lq,rq=qty(L),qty(R)
    def v(us): return sum(c*u for c,u in us)
    if lu and rq and rq[1] is None:   # unit counts = standard
        return 'base' if v(lu)<1000 and max(u for _,u in lu)<=100 else 'from_unit_counts'
    if lu and ru:
        if abs(v(lu)-v(ru))>1e-9: return None
        big=v(lu)>=1000
        if any(isinstance(u,float) for _,u in lu+ru): return 'dec_units'
        if len(lu)==1 and len(ru)>=1 and max(u for _,u in ru)>lu[0][1]: return 'base' if not big else 'compose_units'
        if len(lu)>=2 and len(ru)==1: return 'base' if not big else 'counts_units_in'
        return 'base' if not big else 'regroup_units'
    if lq and lq[1] is None and ru:  # standard = unit counts (expanded/decompose)
        return 'base' if lq[0]<1000 else 'expanded'
    # 73 = 70 + 3
    if lq and lq[1] is None and re.match(rf'^{NUM}( \+ {NUM})+$',R):
        parts=[num(x) for x in R.split(' + ')]
        if sum(parts)!=lq[0]: return None
        return 'base' if lq[0]<1000 else 'expanded'
    return None
def generic(t):
    return arith(t) or place(t)

def unitlab(c,u,b,q):
    return None
def division(t):
    h=t
    m=re.match(rf'^(?:.*?: )?({NUM}) ({UN}) ÷ ({NUM})(?:: | = )({NUM}) ({UN})(?: in the quotient| in each group)?(?:, for each .*)?$',h)
    m2=re.match(rf'^({NUM}) ({UN}) shared into ({NUM}) groups: ({NUM}) ({UN}) in each(?: group)?, ({NUM}) ({UN}) left(?:: remainder {NUM})?$',h)
    if m2: m=m2
    if not m: return None
    c=num(m.group(1)); u=UNITS[m.group(2)]; b=num(m.group(3)); q=num(m.group(4))
    if b>9: return None
    if u==1 and c%b==0 and c//b<=9: return 'base'
    if c<10*b: return 'div_fact_remainder'
    return 'divide'
def leftover(t):
    m=re.match(rf'^({NUM}) ({UN}) − ({NUM}) ({UN}) = ({NUM}) ({UN}) left(?:: remainder {NUM})?$',t)
    if m and UNITS[m.group(2)]==UNITS[m.group(4)]: return 'base'
    m=re.match(rf'^({NUM}) − ({NUM}) = ({NUM}) left(?:: remainder {NUM})?$',t)
    if m: return 'base' if num(m.group(1))<=1000 else 'difference'
def compose_answer(t):
    m=re.match(rf'^(?:quotient|each group:) (.+?) = ({NUM})(?:, remainder {NUM})?(?:: .*)?$',t)
    if not m: return None
    us=unitcounts(m.group(1))
    if not us: return None
    v=sum(c*u for c,u in us)
    return 'base' if v<1000 and max(u for _,u in us)<=100 else 'from_unit_counts'
def bring_down(t):
    # '3 thousands, fewer than 5: 3 thousands and 0 hundreds = 30 hundreds' / '2 tens and 9 ones = 29 ones'
    last=t.split(': ')[-1]
    m=re.match(rf'^(.+?) = ({NUM}) ({UN})$',last)
    if not m: return None
    us=unitcounts(m.group(1))
    if not us: return None
    v=sum(c*u for c,u in us)
    return 'base' if v<1000 else 'counts_units_in'
_g=generic
def generic(t):
    return division(t) or leftover(t) or compose_answer(t) or _g(t) or bring_down(t)
_g3=generic
def generic(t):
    r=_g3(t)
    if r: return r
    h=t.split(': ')[0]
    es=h.split(' = ')
    if len(es)>2:
        return arith(es[0]+' = '+es[-1])
