# julia --startup-file=no docs/theory/certificates/fsrs_average_gain_upper.jl
# A potential for each price certifies all fresh renewal cycles and the stability tail.
struct Interval
    lo::Float64
    hi::Float64
end

point(x) = Interval(x, x)
Base.:+(a::Interval, b::Interval) = Interval(prevfloat(a.lo+b.lo), nextfloat(a.hi+b.hi))
Base.:-(a::Interval, b::Interval) = Interval(prevfloat(a.lo-b.hi), nextfloat(a.hi-b.lo))
function Base.:*(a::Interval, b::Interval)
    products = (a.lo*b.lo, a.hi*b.lo, a.lo*b.hi, a.hi*b.hi)
    Interval(prevfloat(min(products...)), nextfloat(max(products...)))
end
function Base.:/(a::Interval, b::Interval)
    @assert b.lo > 0
    a * Interval(prevfloat(1/b.hi), nextfloat(1/b.lo))
end
magnitude(a) = max(abs(a.lo), abs(a.hi))

function increasing(f, arg)
    lo = setrounding(BigFloat, RoundDown) do
        Float64(f(BigFloat(arg.lo)), RoundDown)
    end
    hi = setrounding(BigFloat, RoundUp) do
        Float64(f(BigFloat(arg.hi)), RoundUp)
    end
    Interval(lo, hi)
end

const curve = point(19.) / point(81.)
const growth = increasing(exp, point(16474.) / point(10000.))
const spacing = point(10461.) / point(10000.)
const lapse_spacing = point(1587.) / point(1000.)
const success_power = point(8633.) / point(10000.)
const lapse_power = point(3246.) / point(10000.)
const lapse_factor = (point(21072.) / point(10000.)) /
    increasing(exp, (point(793.) / point(10000.)) * increasing(log, point(10.)))

struct Witness
    grid::Vector{Float64}
    values::Vector{Float64}
    slopes::Vector{Float64}
    stability_cache::Dict{Float64,Tuple{Interval,Interval}}
    recall_cache::Dict{Float64,Tuple{Interval,Interval}}
    price::Int
    gain::Float64
end

function stability_factors(w, s)
    get!(w.stability_cache, s) do
        (growth * increasing(exp, success_power * increasing(log, point(s))),
         lapse_factor * increasing(expm1, lapse_power * increasing(log1p, point(s))))
    end
end
function recall_factors(w, r)
    get!(w.recall_cache, r) do
        deficit = point(1.) - point(r)
        (increasing(expm1, spacing*deficit), increasing(exp, lapse_spacing*deficit))
    end
end
function segment(w, s)
    searchsortedlast(w.grid,s)
end
function potential(w, s)
    i = segment(w, s)
    i == 0 && return point(first(w.values))
    point(w.values[i]) + point(w.slopes[i])*(point(s)-point(w.grid[i]))
end
function slope_range(w, range)
    first_index, last_index = segment(w, range.lo), segment(w, range.hi)
    last_index == 0 && return point(0.)
    lo, hi = extrema(@view w.slopes[max(1,first_index):last_index])
    Interval(first_index == 0 ? 0. : lo, hi)
end
function successors(w, s, r)
    power, base = stability_factors(w, s)
    increment, factor = recall_factors(w, r)
    raw = base*factor
    point(s) + power*increment, Interval(min(s,raw.lo), min(s,raw.hi))
end

# Integral recall less the gain times age, per unit of stability.
function area(w, r)
    invr = point(1.)/point(r)
    (invr-point(1.))*(point(2.)-point(w.gain)-point(w.gain)*invr)/curve
end

function cover(w, sl, sh, rl, rh, depth=0; trapezoid=false, cap=nothing)
    s, r = Interval(sl,sh), Interval(rl,rh)
    gain = point(w.gain)
    u = point(1.)-r
    if !isnothing(cap) && cap.lo<=sl && sh<=cap.hi
        least = point(sl)/curve*(point(1.)/(point(rh)*point(rh))-point(1.))
        least.lo >= (point(cap.factor)*increasing(sqrt,point(sh))).hi && return 1
    end
    if rl > 0
        ages = s/curve*(point(1.)/(r*r)-point(1.))
        ceil(max(1.,ages.lo)) > floor(ages.hi) && return 1
    end
    # Both successors increase with s and decrease with r. The area peaks at r=g.
    area_hi = area(w, clamp(w.gain, rl, rh)).hi
    zhi, lhi = successors(w, sh, rl)
    high_success = potential(w,zhi.hi).hi
    high_lapse = potential(w,lhi.hi).hi
    fixed = point(1.)-point(w.price)-gain
    if trapezoid
        # Relative to the left-endpoint integral upper bound, the trapezoid
        # correction for this power curve is at most (f'(m)-f'(0))/12.
        correction = (point(rh)-point(1.))*point(.5) +
                     curve*(point(1.)-point(rl)*point(rl)*point(rl))/(point(24.)*point(sl))
        fixed += point(min(0.,correction.hi))
    end
    direct = fixed + s*point(area_hi) + point(rh)*point(high_success) +
             (point(1.)-point(rh))*point(high_lapse)-potential(w,sl)
    direct.hi <= 0 && return 1

    sm, rm = (sl+sh)/2, (rl+rh)/2
    @assert sm-sl == sh-sm && rm-rl == rh-rm && sl < sm < sh && rl < rm < rh
    width_s, width_r = (sh-sl)/sl, 3*(rh-rl)
    if rl > 0
        zm, lm = successors(w,sm,rm)
        center = fixed + point(sm)*area(w,rm) + point(rm)*potential(w,zm.hi) +
                 (point(1.)-point(rm))*potential(w,lm.hi)-potential(w,sm)
        zlo, llo = successors(w,sl,rh)
        zp = slope_range(w, Interval(zlo.lo,zhi.hi))
        lp = slope_range(w, Interval(llo.lo,lhi.hi))
        pow_lo, base_lo = stability_factors(w,sl)
        pow_hi, base_hi = stability_factors(w,sh)
        inc_lo, factor_lo = recall_factors(w,rh)
        inc_hi, factor_hi = recall_factors(w,rl)
        power, base = Interval(pow_lo.lo,pow_hi.hi), Interval(base_lo.lo,base_hi.hi)
        inc, factor = Interval(inc_lo.lo,inc_hi.hi), Interval(factor_lo.lo,factor_hi.hi)
        raw = base*factor
        lapse_ds = lapse_power*(base+lapse_factor)*factor/(point(1.)+s)
        lapse_minus_dr = lapse_spacing*raw
        if raw.lo >= sh
            lapse_ds, lapse_minus_dr = point(1.), point(0.)
        elseif raw.hi > sl
            lapse_ds = Interval(min(1.,lapse_ds.lo),max(1.,lapse_ds.hi))
            lapse_minus_dr = Interval(0.,lapse_minus_dr.hi)
        end
        ar = Interval(min(area(w,rl).lo,area(w,rh).lo),area_hi)
        source_slope = point(w.slopes[segment(w,sl)])
        ds = ar + r*zp*(point(1.)+success_power*power*inc/s) + u*lp*lapse_ds-source_slope
        branch_difference = Interval(potential(w,zlo.lo).lo,high_success) -
                            Interval(potential(w,llo.lo).lo,high_lapse)
        dr = s*point(2.)*(gain-r)/(curve*r*r*r) + branch_difference -
             r*zp*power*spacing*(inc+point(1.)) - u*lp*lapse_minus_dr
        err_s = point(magnitude(ds))*(point(sh)-point(sl))*point(.5)
        err_r = point(magnitude(dr))*(point(rh)-point(rl))*point(.5)
        (center+err_s+err_r).hi <= 0 && return 1
        width_s, width_r = err_s.hi, err_r.hi
    end
    depth < 70 || error("unverified rectangle: ($sl,$sh) x ($rl,$rh)")
    if width_s > width_r
        return 1+cover(w,sl,sm,rl,rh,depth+1;trapezoid,cap)+cover(w,sm,sh,rl,rh,depth+1;trapezoid,cap)
    end
    1+cover(w,sl,sh,rl,rm,depth+1;trapezoid,cap)+cover(w,sl,sh,rm,rh,depth+1;trapezoid,cap)
end

function verify_tail(w)
    S, k, g = point(16*last(w.grid)), point(last(w.slopes)), point(w.gain)
    intercept = maximum((point(y)-k*point(x)).hi for (x,y) in zip(w.grid,w.values))
    shift = (point(intercept)-potential(w,S.lo)+k*S)/S
    loss = lapse_factor*increasing(exp,lapse_spacing)*
           increasing(exp, (lapse_power-point(1.))*increasing(log,S))
    gamma_factor = growth*increasing(exp,(success_power-point(1.))*increasing(log,S))
    # The maximum of ((2-g)/r-g/r^2)/c occurs at 2g/(2-g).
    peak = point(2.)*g/(point(2.)-g)
    for j in 0:8191
        a, b = j/8192, (j+1)/8192
        r = Interval(clamp(peak.lo,a,b),clamp(peak.hi,a,b))
        f = ((point(2.)-g)/r-g/(r*r))/curve
        # expm1(k*u)/u <= expm1(k) by convexity; the additional bound
        # r*expm1(k*u)/u <= exp(k-1) follows by maximizing k*r*exp(k*(1-r)).
        coeff = min((point(b)*increasing(expm1,spacing)).hi,
                    increasing(exp,spacing-point(1.)).hi)
        @assert (f+k*(gamma_factor*point(coeff)+loss-point(1.))+
                 point(max(0.,shift.hi))).hi <= 0
    end
    # The potential absorbs the possible centered reward before the last review.
    @assert k.lo >= ((point(2.)-g)*(point(2.)-g)/(point(4.)*curve*g)).hi
end

function load_witness(price)
    @assert price in (5000,100000)
    top, gain, k = price == 5000 ? (28,prevfloat(.233),17.82) : (26,prevfloat(.0045),950.4)
    @assert gain < (price == 5000 ? 233//1000 : 45//10000)
    grid = [ldexp(1+j/32,i) for i in -6:top-1 for j in 0:31]
    push!(grid,2.0^top)
    witness = joinpath(@__DIR__,"fsrs_gain_upper_$price.txt")
    integers = parse.(Int64,split(read(witness,String)))
    @assert length(grid)==length(integers) && issorted(integers) && first(integers)==0
    @assert all(x->0<=x<2^52,integers)
    # Differences are exact integers divided by powers of two.
    values = Float64.(integers)
    slopes = diff(values)./diff(grid)
    push!(slopes,k)
    Witness(grid,values,slopes,Dict(),Dict(),price,gain)
end

function verify(price)
    w = load_witness(price)
    grid, gain = w.grid, w.gain
    top = exponent(last(grid))
    d = first(grid)
    recall_one = point(1.)/increasing(sqrt,point(1.)+curve/point(d))
    _, protected = successors(w,d,recall_one.hi)
    @assert protected.lo >= d
    boxes = sum(cover(w,grid[i],grid[i+1],0.,1.) for i in 1:length(grid)-1)
    for octave in top:top+3, j in 0:31
        boxes += cover(w,ldexp(1+j/32,octave),ldexp(1+(j+1)/32,octave),0.,1.)
    end
    verify_tail(w)
    println("price ", price, ", ", boxes, " boxes and the exterior verified, gain <= ", gain)
end

if abspath(PROGRAM_FILE) == @__FILE__
    verify(5000)
    verify(100000)
end
