# julia --startup-file=no docs/theory/certificates/fsrs_gain_comparison.jl
include("fsrs_average_gain_upper.jl")

function comparison_grid()
    grid = [ldexp(1+j/1024,i) for i in -6:33 for j in 0:1023]
    push!(grid, 2.0^34)
end

function comparison_witness(grid, ordinates, tail_slope, gain)
    @assert length(grid) == length(ordinates)
    @assert first(ordinates) == 0 && issorted(ordinates)
    @assert all(x -> 0 <= x < 2^52, ordinates)
    # Knot widths and ordinate units are powers of two, so slopes are exact.
    values = Float64.(ordinates) ./ 4096
    slopes = diff(values) ./ diff(grid)
    push!(slopes, tail_slope)
    Witness(grid, values, slopes, Dict(), Dict(), 5000, gain)
end

function lower_box(w,sl,sh,m)
    @assert 1 <= m < 2^51
    s=Interval(sl,sh)
    recall(x)=point(1.)/increasing(sqrt,point(1.)+curve*point(m)/point(x))
    rl,rh=recall(sl).lo,recall(sh).hi
    r=Interval(rl,rh)
    u=point(1.)-r
    # Lower bound using the trapezoid sum and a Lipschitz enclosure at fixed m.
    sm=(sl+sh)/2
    @assert sm-sl == sh-sm
    rm=recall(sm)
    zm,lm=successors(w,sm,rm.hi)
    hz,hl=potential(w,zm.lo),potential(w,lm.lo)
    reward=point(2*m)/(point(1.)+point(1.)/rm)+(point(1.)+rm)*point(.5)
    center=reward-point(w.price)-point(w.gain)*point(m+1)+point(rm.lo)*hz+(point(1.)-point(rm.lo))*hl-potential(w,sm)
    zl,ll=successors(w,sl,rh)
    zh,lh=successors(w,sh,rl)
    ll.lo>=1. || return -Inf
    zp=slope_range(w,Interval(zl.lo,zh.hi))
    lp=slope_range(w,Interval(ll.lo,lh.hi))
    fixed_slope=point(w.slopes[segment(w,sl)])
    p0,b0=stability_factors(w,sl)
    p1,b1=stability_factors(w,sh)
    i0,f0=recall_factors(w,rh)
    i1,f1=recall_factors(w,rl)
    power=Interval(p0.lo,p1.hi)
    base=Interval(b0.lo,b1.hi)
    inc=Interval(i0.lo,i1.hi)
    fac=Interval(f0.lo,f1.hi)
    raw=base*fac
    dr=r*(point(1.)-r*r)/(point(2.)*s)
    dz=point(1.)+power*(success_power*inc/s-spacing*(point(1.)+inc)*dr)
    dl=lapse_power*(base+lapse_factor)*fac/(point(1.)+s)-lapse_spacing*raw*dr
    if raw.lo>=sh
        dl=point(1.)
    elseif raw.hi>sl
        dl=Interval(min(1.,dl.lo),max(1.,dl.hi))
    end
    HZ=Interval(potential(w,zl.lo).lo,potential(w,zh.hi).hi)
    HL=Interval(potential(w,ll.lo).lo,potential(w,lh.hi).hi)
    ds=u*u/(curve*r)+dr*point(.5)+dr*(HZ-HL)+r*zp*dz+u*lp*dl-fixed_slope
    err=point(magnitude(ds))*(point(sh)-point(sl))*point(.5)
    second_order=curve*(point(1.)-r*r*r)/(point(24.)*s)
    fourth_order=curve*curve*curve*(point(1.)-r*r*r*r*r*r*r)/(point(384.)*s*s*s)
    (center-err+point(max(0.,(second_order-fourth_order).lo))).lo
end
function checklower(w,lo,hi,m0,m1,sl=lo,sh=hi,depth=0)
    t=((sl+sh)/2-lo)/(hi-lo)
    mm=round(Int,exp((1-t)*log(m0)+t*log(m1)))
    for m in unique((mm,m0,m1))
        lower_box(w,sl,sh,m)>=0 && return 1
    end
    depth<28 || error("failed lower $sl $sh $m0 $m1")
    mid=(sl+sh)/2
    1+checklower(w,lo,hi,m0,m1,sl,mid,depth+1)+checklower(w,lo,hi,m0,m1,mid,sh,depth+1)
end

function verify_unrestricted_floor()
    grid = comparison_grid()
    file = joinpath(@__DIR__, "fsrs_gain_lower_control.txt.gz")
    data = reshape(parse.(Int64, split(read(`gzip -dc $file`, String))), 2, :)
    ages = data[2,:]
    @assert all(m -> 1 <= m < 2^51, ages)
    gain = 0.22406992
    @assert gain > 22406991//100000000
    w = comparison_witness(grid, data[1,:], 0., gain)
    count = sum(checklower(w, grid[i], grid[i+1], ages[i], ages[i+1])
                for i in searchsortedfirst(grid,1.):length(grid)-1)
    println("Unrestricted gain >= ", gain, " verified on ",count," intervals")
end

function verify_restricted_ceiling()
    grid = comparison_grid()
    file = joinpath(@__DIR__, "fsrs_gain_cap_upper.txt.gz")
    ordinates = parse.(Int64, split(read(`gzip -dc $file`, String)))
    gain = 0.2240699
    @assert gain < 224069905//1000000000
    w = comparison_witness(grid, ordinates, 18., gain)
    cap = (lo=115000., hi=162000., factor=202.)
    d = first(grid)
    r = point(1.)/increasing(sqrt,point(1.)+curve/point(d))
    _, lapse = successors(w,d,r.hi)
    @assert lapse.lo >= d
    count = sum(cover(w,grid[i],grid[i+1],0.,1.;trapezoid=true,cap)
                for i in 1:length(grid)-1)
    for octave in 34:37, j in 0:31
        left = ldexp(1+j/32,octave)
        right = ldexp(1+(j+1)/32,octave)
        count += cover(w,left,right,0.,1.;trapezoid=true,cap)
    end
    verify_tail(w)
    println("Restricted gain <= ",gain," verified on ",count," rectangles and the exterior")
end

if abspath(PROGRAM_FILE) == @__FILE__
    verify_unrestricted_floor()
    verify_restricted_ceiling()
end
