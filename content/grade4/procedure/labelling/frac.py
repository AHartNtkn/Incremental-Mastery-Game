import re
from fractions import Fraction as Fr
BASE_DEN={1,2,3,4,6,8}
TOK=re.compile(r'(\d[\d,]*) (\d+)/(\d+)|(\d+)/(\d+)|(\d[\d,]*\.\d+)|(\d[\d,]*)')
def term(s):
    """parse one number: ('whole'|'frac'|'mixed'|'dec', value, den)"""
    s=s.strip().strip('()').strip()
    m=re.fullmatch(r'(\d[\d,]*) (\d+)/(\d+)',s)
    if m: return ('mixed',int(m.group(1).replace(',',''))+Fr(int(m.group(2)),int(m.group(3))),int(m.group(3)))
    m=re.fullmatch(r'(\d+)/(\d+)',s)
    if m: return ('frac',Fr(int(m.group(1)),int(m.group(2))),int(m.group(2)))
    m=re.fullmatch(r'(\d[\d,]*)\.(\d+)',s)
    if m: return ('dec',Fr(m.group(0).replace(',','')),10**len(m.group(2)))
    m=re.fullmatch(r'\d[\d,]*',s)
    if m: return ('whole',Fr(int(s.replace(',',''))),1)
    return None
def expr(s):
    """flat expression of terms joined by one kind of op; returns (op, [terms]) or (None,[term])"""
    s=s.strip()
    if s.startswith('(') and s.endswith(')') and s.count('(')==1: s=s[1:-1]
    for op in [' + ',' − ',' × ']:
        if op in s:
            parts=s.split(op)
            ts=[term(p) for p in parts]
            if None in ts: return None
            if any(o in s for o in [' + ',' − ',' × '] if o!=op): return None
            return (op.strip(),ts)
    t=term(s)
    return (None,[t]) if t else None
def value(e):
    op,ts=e
    if op is None: return ts[0][1]
    v=ts[0][1]
    for t in ts[1:]:
        v = v+t[1] if op=='+' else v-t[1] if op=='−' else v*t[1]
    return v
def kinds(e): return {t[0] for t in e[1]}
def dens(e): return {t[2] for t in e[1] if t[0] in('frac','mixed')}
def pair(L,R):
    """label the move from expression L to expression R (both parsed), or None"""
    if value(L)!=value(R): return None
    lop,lt=L; rop,rt=R
    lk,rk=kinds(L),kinds(R)
    if 'dec' in lk|rk:
        if lop is None and rop is None:
            if lk=={'dec'} and rk<= {'frac','mixed'}: return 'decimal_to_fraction'
            if rk=={'dec'} and lk<= {'frac','mixed'}: return 'to_decimal'
            if rk=={'dec'} and lk=={'whole'} or lk=={'dec'} and rk=={'whole'}: return 'base'
        if lop=='+' and rop is None and len(lt)==2 and sorted(t[0] for t in lt)==['dec','whole'] and all(t[1]<1 for t in lt if t[0]=='dec'):
            return 'dec_notation'  # a whole number and a decimal less than 1 written as one decimal
        if lop in('+','−') and rop is None and lk<= {'dec','whole'}: return 'dec_sum' if lop=='+' else 'dec_difference'
        return None
    if lop in ('+','−'):
        if rop is None or (rop in('+','−') and len(rt)<len(lt)):
            if lk=={'frac'}:
                ds=dens(L)
                if len(ds)==1: return 'frac_add_like' if lop=='+' else 'frac_sub_like'
                return 'frac_add_tenths_hundredths' if lop=='+' and ds<={10,100} else None
            if lk=={'whole'}: return None   # whole arithmetic handled elsewhere
            if lop=='+' and len(lt)==2 and lk=={'whole','frac'} and rk=={'mixed'} : return 'mixed_notation'
            if lop=='+' and len(lt)==2 and lk=={'whole','frac'} and rop is None and rk=={'frac'}: 
                return 'frac_add_like' if len(dens(L))==1 else None
            return 'mixed_add' if lop=='+' else 'mixed_sub'
        return None
    if lop=='×':
        if len(lt)==2 and lt[0][0]=='whole' and lt[1][0] in('frac','mixed') or len(lt)==2 and lt[1][0]=='whole' and lt[0][0] in ('frac','mixed'):
            f=lt[1] if lt[0][0]=='whole' else lt[0]
            if rop is None and f[0]=='frac' and f[1]==1: return 'whole_as_fraction' if f[2] not in (1,2,3,4,6,8) else 'base'  # k × d/d = k
            if rop is None: return 'whole_times_frac' if f[0]=='frac' else 'whole_times_mixed'
            if rop=='+' : return 'whole_times_mixed' if f[0]=='mixed' else None
        return None
    if lop is None:
        a=lt[0]
        if rop=='+':
            if a[0]=='mixed' and len(rt)==2 and {t[0] for t in rt}=={'whole','frac'}: return 'mixed_notation'
            if a[0] in ('frac','whole','mixed') and rk<= {'frac'}: return 'frac_decompose'
            if a[0]=='frac' and rk<={'frac','whole'}: return 'frac_decompose'
            if a[0]=='mixed': return 'frac_decompose'
            return None
        if rop=='×' and len(rt)==2 and rt[0][0]=='whole' and rt[1][0]=='frac':
            return 'as_whole_times_unit' if rt[1][1].numerator==1 else 'frac_as_whole_times'
        if rop is None:
            b=rt[0]
            if a[0]=='whole' and b[0]=='frac' or a[0]=='frac' and b[0]=='whole':
                d=b[2] if b[0]=='frac' else a[2]
                return 'base' if d in BASE_DEN else 'whole_as_fraction'
            if a[0]=='frac' and b[0]=='mixed': return 'to_mixed'
            if a[0]=='mixed' and b[0]=='frac': return 'mixed_to_fraction'
            if a[0]=='frac' and b[0]=='frac':
                if a[2]==b[2]: return None
                if a[2] in BASE_DEN and b[2] in BASE_DEN: return 'base'
                return 'equiv_scale' if b[2]>a[2] else 'equiv_reduce'
            if a[0]=='mixed' and b[0]=='mixed':
                return 'mixed_rename' if a[2]==b[2] else ('equiv_scale' if b[2]>a[2] else 'equiv_reduce')
            if a[0]=='whole' and b[0]=='mixed': return 'mixed_rename'
            if a[0]=='mixed' and b[0]=='whole': return 'whole_as_fraction' if a[2] not in BASE_DEN else 'base'
    return None
RANK=['base','mixed_notation','dec_notation','whole_as_fraction','frac_decompose','mixed_rename','as_whole_times_unit','frac_as_whole_times','equiv_scale','equiv_reduce','to_decimal','decimal_to_fraction','to_mixed','mixed_to_fraction','frac_add_like','frac_sub_like','frac_add_tenths_hundredths','whole_times_frac','whole_times_mixed','mixed_add','mixed_sub','dec_sum','dec_difference']
def chain(t):
    """'E1 = E2 = E3' (head before ':' or parenthetical) -> most advanced label among the moves"""
    best=None
    for seg in [t.split(': ')[0], t.split(': ')[-1]] if ': ' in t else [t]:
        seg=re.sub(r' \(.*?\)$','',seg.strip())
        seg=re.sub(r'\((\d+) × (\d+)\)/(\d+)',lambda m:f'{int(m.group(1))*int(m.group(2))}/{m.group(3)}',seg)  # (k × n)/d is the fraction kn/d
        es=[e for i,e in enumerate(seg.split(' = ')) if i==0 or e!=seg.split(' = ')[i-1]]
        if len(es)<2: continue
        ps=[expr(e) for e in es]
        if None in ps: continue
        labs=[]
        for L,R in zip(ps,ps[1:]):
            try: l=pair(L,R)
            except ZeroDivisionError: l=None
            if l is None: labs=None; break
            labs.append(l)
        if labs:
            lab=max(labs,key=RANK.index)
            if best is None or RANK.index(lab)>RANK.index(best): best=lab
    return best
if __name__=='__main__':
    for t in ['3/10 + 6/10 = 9/10','4 + 3/6 = 4 3/6','3/6 + 3/6 = 6/6 = 1','4 2/3 = 4 + 2/3','14/7 = 7/7 + 7/7','5/6 = 2/6 + 3/6 (3 4/6 needs 2/6 to make 4)','3 4/6 + 2/6 = 4','53/100 = 0.53','4 = 40/10','3 4/4 − 1/4 = 3 3/4','4 = 3 4/4','8/3 − 3/3 = 5/3','5 × 1/2 = 5/2','7/9 = 7 × 1/9','12 5/10 = 12.5','1/5 = 2/10','4 × 3/3 = 12/3','6/5 − 2/5 = 4/5']:
        print(t,'->',chain(t))
