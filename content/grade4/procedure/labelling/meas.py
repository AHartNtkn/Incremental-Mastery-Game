import re
from gen import NUM,num,arith
U=r'(?:ft|in|yd|mi|lb|oz|gal|qt|pt|c|fl oz|h|min|s|km|m|cm|mm|kg|g|L|mL|sq \w+|days?|weeks?|°)'
TIME={('h','min'),('min','s')}
def meas(t):
    h=t.split(': ')[0].strip()
    h=re.sub(r' \(.*?\)$','',h)
    m=re.fullmatch(rf'1 ({U}) = ({NUM}) ({U})',h)
    if m:
        return 'base' if (m.group(1),m.group(3))==('h','min') else 'unit_ratio'
    m=re.fullmatch(rf'({NUM}) ({U}) = (?:({NUM}) × ({NUM}) ({U}) = )?({NUM}) ({U})',h)
    if m and m.group(2)!=m.group(7):
        if num(m.group(1))==1 and m.group(3) is None: return 'unit_ratio'
        return 'convert'
    # arithmetic with one unit throughout: strip units
    if re.search(rf'\d ({U})\b',h):
        us=set(re.findall(rf'\d ({U})\b',h))
        if len(us)==1:
            s=re.sub(rf'(\d) {re.escape(us.pop())}\b',r'\1',h)
            s=re.sub(r'^[A-Za-z] = ','',s)
            return arith(s)
    return None
if __name__=='__main__':
    for t in ['1 ft = 12 in','3 h = 3 × 60 min = 180 min','8 in + 7 in = 15 in','2 qt = 2 × 2 pt = 4 pt','1 h = 60 min','26 ft = 312 in','A = 6 m × 2 m']: print(t,meas(t))
