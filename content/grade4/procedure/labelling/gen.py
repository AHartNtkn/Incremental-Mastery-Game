import re
UNITS={'one':1,'ones':1,'ten':10,'tens':10,'hundred':100,'hundreds':100,'thousand':1000,'thousands':1000,
 'ten thousand':10**4,'ten thousands':10**4,'hundred thousand':10**5,'hundred thousands':10**5,'million':10**6,'millions':10**6,
 'tenth':0.1,'tenths':0.1,'hundredth':0.01,'hundredths':0.01}
UN='(?:hundred thousands?|ten thousands?|millions?|thousands?|hundreds?|tens?|ones?|tenths?|hundredths?)'
NUM=r'\d[\d,]*'
def num(s): return int(s.replace(',',''))
Q=re.compile(rf'^({NUM})(?: ({UN}))?$')
def qty(s):
    s=s.strip(); m=Q.match(s)
    if not m: return None
    return (num(m.group(1)), UNITS[m.group(2)] if m.group(2) else None)
def unitcounts(s):
    """'1 ten thousand 7 thousands 8 hundreds' -> list of (c,u) or None"""
    s=s.strip(); parts=re.findall(rf'({NUM}) ({UN})',s)
    rest=re.sub(rf'({NUM}) ({UN})','',s).replace(',','').replace('and','').replace('left','').strip()
    if not parts or rest: return None
    return [(num(c),UNITS[u]) for c,u in parts]
def head(t):
    return re.sub(r', fewer than \d+$','',t.split(':')[0].strip())
def _res(s):
    us=unitcounts(s)
    if us and len(us)>1: return (sum(c*u for c,u in us),None)
    return qty(s)
ARITH=re.compile(rf'^(.+?) ([+−×÷]) (.+?) = (.+)$')
def arith(t):
    """whole-number arithmetic step -> label or None"""
    h=head(t)
    m=re.match(rf'^((?:{NUM}(?: {UN})?)(?: [+−×÷] (?:{NUM}(?: {UN})?))+) = ({NUM}(?: {UN})?)(?: = ((?:{NUM}(?: {UN})?)(?: {NUM} {UN})*))?$',h)
    if not m: return None
    lhs=m.group(1); ops=re.findall(r' ([+−×÷]) ',lhs)
    if len(set(ops))!=1: return None
    op=ops[0]; terms=[qty(x) for x in re.split(r' [+−×÷] ',lhs)]; res=[qty(m.group(2))]+([_res(m.group(3))] if m.group(3) else [])
    if None in terms or None in res: return None
    units={u for _,u in terms+res if u is not None}
    if any(isinstance(u,float) for u in units): return None
    val=lambda q:q[0]*(q[1] or 1)
    if op in '+−':
        us={q[1] or 1 for q in terms}
        if len(us)==1:  # like units: counting units
            cs=[q[0] for q in terms]+[res[0][0]]
            within=max(val(q) for q in terms+res[:1])<=1000  # base.json add_sub_within_1000 is by value
            if max(cs)<=1000 and (len(res)==1 or val(res[1])<=1000 or res[0][1] in (None,1)): return 'base' if within else 'unit_add_sub'
            if max(cs)<=1000 and len(res)==2: return ('base' if within else 'unit_add_sub') if val(res[1])<1000 and (res[1][1] or 1)<=100 else 'base+compose'
        vs=[val(q) for q in terms]
        if us=={1}:
            def tz(x):
                k=0
                while x%10==0 and x>0: x//=10; k+=1
                return k
            k=min(tz(x) for x in vs+[val(res[0])])
            if k>=1 and max(vs+[val(res[0])])//10**k<=1000: return 'base' if max(vs+[val(res[0])])<=1000 else 'unit_add_sub'  # counts of one unit 10^k
            if op=='+' and len({tz(x) for x in vs})==len(vs) and all(x//10**tz(x)<=9 for x in vs):
                return 'base' if sum(vs)<1000 else 'from_expanded'  # a number written from its place values
        if op=='+': return 'base' if sum(vs)<=1000 else 'sum'
        return 'base' if vs[0]<=1000 else 'difference'
    if op=='×':
        if len(terms)!=2: return 'product'
        A=val(terms[0]); B=val(terms[1])
        def sig(x):
            k=0
            while x%10==0 and x>0: x//=10; k+=1
            return x,k
        (d1,i),(d2,j)=sig(A),sig(B)
        if A==1 or B==1: return 'base'
        if (d1==1 and i>=1) or (d2==1 and j>=1): return 'times_ten'  # one factor a power of ten
        if d1<=9 and d2<=9:
            if i==0 and j==0: return 'base'
            if i==0 or j==0: return 'unit_times_digit'
            return 'unit_times_unit'
        if (d1==1 and i>=1) or (d2==1 and j>=1): return 'times_ten'
        return 'product'
    if op=='÷':
        if len(terms)!=2: return None
        (a,ua),(b,ub)=terms
        if (ua or 1)==1 and (ub or 1)==1 and b<=9 and a%b==0 and a//b<=9: return 'base'
        if b in (10,100,1000) and (ub or 1)==1: return 'div_ten'
        A=a*(ua or 1)
        k=A
        while k%10==0 and k>0: k//=10
        if b<=9 and k<10*b: return 'div_fact_remainder'
        return 'divide'
