# Check the sufficient secant conditions in the research note at s = 50000.
# The check does not establish the hypotheses on the true fresh bias.
include("fsrs_average_gain_upper.jl")

function root_at(age)
    increasing(sqrt,point(1.)+curve*age/point(50000.))
end

function after_review(w, ages)
    r = point(1.)/root_at(ages)
    zlo, llo = successors(w,50000.,min(1.,r.hi))
    zhi, lhi = successors(w,50000.,r.lo)
    scale = point(100.)/point(99.)
    z = scale*Interval(potential(w,zlo.lo).lo,potential(w,zhi.hi).hi)
    l = scale*Interval(potential(w,llo.lo).lo,potential(w,lhi.hi).hi)
    (; r, z, l)
end

function certify_ages(w, fixed_age, fixed, start, stop)
    ages = Interval(start,stop)
    candidate = after_review(w,ages)
    low_price = w.price == 5000
    early, late = low_price ? (candidate,fixed) : (fixed,candidate)
    first, last = low_price ? (ages,point(fixed_age)) : (point(fixed_age),ages)
    # Each term uses an increasing secant. The middle term enters with a minus.
    small = (point(1.)-early.r)*(late.l-early.l)
    cross = (early.r-late.r)*(early.z-late.l)
    large = late.r*(late.z-early.z)
    one, tenth, permil = point(1.),point(1.)/point(10.),point(1.)/point(1000.)
    if low_price
        area = point(2.)/(root_at(first+one)+root_at(last+one))
        gap = (last-first)*(area-point(233.)/point(1000.)) +
              (one-tenth)*small-(one+permil)*cross+(one-permil)*large
    else
        area = point(2.)/(root_at(first)+root_at(last))
        gap = (last-first)*(point(4245.)/point(1000000.)-area) -
              (one+tenth)*small+(one-permil)*cross-(one+permil)*large
    end
    threshold = low_price ? 5 : 50
    gap.lo > threshold && return 1
    start < stop || error("Insufficient margin at age $start: $gap")
    mid = start+div(stop-start,2)
    certify_ages(w,fixed_age,fixed,start,mid)+certify_ages(w,fixed_age,fixed,mid+1,stop)
end

for (price, k, start, stop) in ((5000,35600,0,29299),(100000,27100,29300,10^12-1))
    w = load_witness(price)
    n = certify_ages(w,k,after_review(w,point(k)),start,stop)
    println("price ",price,", conditional strict comparison verified on ",n," integer ranges")
end
