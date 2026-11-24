# Replace a long training delay by two shorter reviews in the limiting D=10 arm.
include("fsrs_high_price.jl")

function training_step(w,s,m)
    @assert 1 <= m < 2^53
    r = point(1.)/increasing(sqrt,point(1.)+curve*point(m)/point(s))
    z,l = successors(w,s,r.hi)
    # All three coordinates may be rounded down in the virtual policy.
    (; r=point(r.lo), z=z.lo, l=l.lo)
end

# Suggest an integer training age that reaches target on success. The actual
# coverage check uses training_step with directed rounding.
function targeting_age(s,target)
    deficit = log1p(max(0.,target-s)/(exp(1.6474)*s^.8633))/1.0461
    deficit >= .9999 && return nothing
    1+ceil(Int,s/(19/81)*expm1(-2*log1p(-deficit)))
end

function repair_bound(w,s,target,repair)
    @assert s>=1 && target<=repair.target
    s>=target && return point(0.)
    fallback = point(repair.cap) # Verified from one by certify_training_comparison.
    m = targeting_age(s,target)
    isnothing(m) && return fallback
    next = training_step(w,s,m)
    if next.z>=target && next.l>=1
        upper = point(1.)+(point(1.)-next.r)*fallback
        return point(min(upper.hi,fallback.hi))
    end
    fallback
end

function cover_training(w,s,repair,a,b,depth=0)
    z,l = successors(w,s,a)
    target, low = z.hi,l.hi
    # The comparator has high mass b and upper destinations evaluated at a.
    # Choose a first age near half the competing delay, capped at 60,000 days.
    mid = (a+b)/2
    m = round(Int,min(60000.,.48*s/(19/81)*(1/mid^2-1)))
    first = training_step(w,s,max(1,m))
    n = targeting_age(first.z,target)
    if !isnothing(n)
        second = training_step(w,first.z,n)
        surplus = first.r*second.r-point(b)
        _, after_harvest = successors(w,second.z,0.)
        if second.z>=target && surplus.lo>=0 && after_harvest.lo>=low
            first_repair = repair_bound(w,first.l,low,repair)
            second_repair = repair_bound(w,second.l,low,repair)
            extra = first.r+surplus+(point(1.)-first.r)*first_repair+
                    first.r*(point(1.)-second.r)*second_repair
            gap = surplus*point(second.z)-point(ceiling_gain)*extra
            gap.lo>0 && return (1,gap.lo)
        end
    end
    depth<26 || error("Unverified recall interval ($a,$b)")
    left,lo = cover_training(w,s,repair,a,mid,depth+1)
    right,hi = cover_training(w,s,repair,mid,b,depth+1)
    left+right,min(lo,hi)
end

function verify_training_cutoff()
    w = Witness([],[],[],Dict(),Dict(),0,ceiling_gain)
    for (s,k,cutoff,repair,margin) in (
            (50000.,28000,44000,(target=280.,cap=25.),358.),
            (150000.,45000,78000,(target=420.,cap=31.),30.))
        certify_training_comparison(w,s,k,repair.target,repair.cap,margin)
        r = point(1.)/increasing(sqrt,point(1.)+curve*point(cutoff)/point(s))
        count,gap = cover_training(w,s,repair,0.,r.hi)
        println("At stability ",s,", every training age >= ",cutoff,
                " is dominated on ",count," intervals; minimum advantage ",gap)
    end
end

# Conditional low-price test: an upper local secant and a lower bound on
# the change of adjacent secant slopes. This does not assert those bounds.
function check_low_price_geometry()
    s,k = 150000.,80000
    power = growth*increasing(exp,success_power*increasing(log,point(s)))
    root(m) = increasing(sqrt,point(1.)+curve*point(m)/point(s))
    function terms(m)
        t = root(m)
        r = point(1.)/t
        u = point(1.)-r
        increment = power*increasing(expm1,spacing*u)
        (; u, a=r/u, length=point(m+1)/u, increment, t)
    end
    late = terms(k)
    area = point(2*(k+1))/(point(1.)+root(k+1))
    upper_slope = point(126.)/point(5.)
    bend = point(28.)/point(1000000.)
    gain = Interval((point(2049.)/point(10000.)).lo,(point(233.)/point(1000.)).hi)
    gap = Inf
    for m in 1:77999
        early = terms(m)
        upper_area = point(1.)+point(2*m)/(point(1.)+early.t)
        flow = (area-point(5000.))/late.u-(upper_area-point(5000.))/early.u-
               gain*(late.length-early.length)
        coef = late.a*late.increment-early.a*early.increment
        penalty = late.a*(late.increment-early.increment)*late.increment*bend/point(2.)
        lower = flow+point(min(0.,coef.lo))*upper_slope-penalty
        gap = min(gap,lower.lo)
    end
    @assert gap>30
    println("Conditional normalized low-price advantage > ",gap," over ages 1 through 77999")
end

verify_training_cutoff()
check_low_price_geometry()
