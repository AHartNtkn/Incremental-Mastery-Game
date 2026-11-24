# julia --startup-file=no docs/theory/certificates/fsrs_stability_band.jl
include("fsrs_high_price.jl")
const band_lo=115000.
const band_hi=175000.
# Real target deficit is in [ul,uh]. The first training review splits that
# deficit, and the second aims at the original success stability.
function bandgap(sl,sh,ul,uh)
    s=Interval(sl,sh);u=Interval(ul,uh)
    xi=growth*increasing(exp,(success_power-point(1.))*increasing(log,s))
    v1=u*point(.48)
    # Rounding up the real age raises the deficit by at most c/(2s).
    v1=Interval(v1.lo,(v1+curve/(point(2.)*s)).hi)
    e1=increasing(expm1,spacing*v1)
    est=increasing(expm1,spacing*u)
    f1=point(1.)+xi*e1
    need=(est-e1)/increasing(exp,success_power*increasing(log,f1))
    need=Interval(max(0.,need.lo),max(0.,need.hi))
    v2=increasing(log1p,need)/spacing
    v2=Interval(v2.lo,(v2+curve/(point(2.)*s*f1)).hi)
    v2.hi<1 || return -Inf
    surplus=u-v1-v2+v1*v2
    surplus.lo<=0 && return -Inf
    # Lapse recovery, allowing one targeted success and the 25-review fallback.
    lapsebase=lapse_factor*increasing(expm1,lapse_power*increasing(log1p,s))
    low=lapsebase*increasing(exp,lapse_spacing*u)
    @assert low.hi<=435
    loss1=lapsebase*increasing(exp,lapse_spacing*v1)
    sf=s*f1
    loss2=lapse_factor*increasing(expm1,lapse_power*increasing(log1p,sf))*increasing(exp,lapse_spacing*v2)
    function repair(x)
        @assert x.lo>=1 && x.hi<sl
        need=max(0.,(low-x).hi)
        inc=growth*increasing(exp,success_power*increasing(log,x))
        d=increasing(log1p,point(need)/inc)/spacing+curve/(point(2.)*x)
        @assert (lapse_factor*increasing(expm1,lapse_power*increasing(log1p,x))).lo>1
        point(min(25.,(point(1.)+d*point(25.)).hi))
    end
    t1,t2=repair(loss1),repair(loss2)
    more=point(1.)-v1+surplus+v1*t1+(point(1.)-v1)*v2*t2
    (surplus*s*(point(1.)+xi*est)-point(ceiling_gain)*more).lo
end
function verifyband(sl,sh,ul,uh,depth=0)
    margin=bandgap(sl,sh,ul,uh)
    margin>0 && return 1,margin
    depth<26 || error("failed ($sl,$sh) ($ul,$uh)")
    um=(ul+uh)/2
    a,la=verifyband(sl,sh,ul,um,depth+1)
    b,lb=verifyband(sl,sh,um,uh,depth+1)
    a+b,min(la,lb)
end
function check()
    n=0;g=Inf; h=Inf
    w=Witness([],[],[],Dict(),Dict(),0,ceiling_gain)
    ages = parse.(Int, split(read(joinpath(@__DIR__, "fsrs_repair_435.txt"),String)))
    grid,times = certify_repair_times(w,435.,(i,x)->ages[i])
    @assert length(grid) == length(ages) && times[1] < 25
    for (start,bound) in ((64.,16.), (84.,14.))
        i = searchsortedfirst(grid,start)
        @assert grid[i] == start && times[i] < bound
    end
    for sl in band_lo:96:band_hi-1
        sh=min(sl+96,band_hi)
        # One training review, then either harvest or regenerate to the upper lapse destination.
        s=Interval(sl,sh); m=round(Int,(sl>=162000 ? .32 : .3)*(sh+sl)/2)
        r=point(1.)/increasing(sqrt,point(1.)+curve*point(m)/s)
        # Stable evaluation of r*z-s, retaining its dependence on the same s.
        u=point(1.)-r
        zminus=growth*increasing(exp,success_power*increasing(log,s))*increasing(expm1,spacing*u)
        _,l=successors(w,sl,r.hi);_,dest=successors(w,sh,0.)
        @assert l.lo>= (sl>=162000 ? 84 : 64) && dest.hi<=435
        margin=(r*zminus-u*s-point(ceiling_gain)*(r+u*point(sl>=162000 ? 14. : 16.))).lo
        margin>0 || error("failed harvest at $sl: $margin")
        h=min(h,margin)
        # m >= 202 sqrt(s) gives this lower bound on the deficit.
        x=curve*point(202.)/increasing(sqrt,point(sh))
        ul=(point(1.)-point(1.)/increasing(sqrt,point(1.)+x)).lo
        a,mn=verifyband(sl,sh,ul,1.)
        n+=a;g=min(g,mn)
    end
    println("band ",n," margin ",g," harvest margin ",h)
end
check()
