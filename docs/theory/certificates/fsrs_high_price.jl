# Two-sided certificate for the limiting harvest reward per review at D = 10.
include("fsrs_average_gain_upper.jl")
using SparseArrays, LinearAlgebra
const ceiling_gain = 101.5
const top_octave = 21

function limit_bound(w, sl, sh, rl, rh, harvest=false, depth=0)
    if !harvest && rl > 0
        ages = Interval(sl,sh)/curve*(point(1.)/(Interval(rl,rh)*Interval(rl,rh))-point(1.))
        ceil(max(1.,ages.lo)) > floor(ages.hi) && return 1
    end
    zlo, llo = successors(w,sl,rh)
    zhi, lhi = successors(w,sh,rl)
    hi_success, hi_lapse = potential(w,zhi.hi), potential(w,lhi.hi)
    payoff(s) = point(harvest ? s : 0.)
    direct = payoff(sh)+point(rh)*hi_success+(point(1.)-point(rh))*hi_lapse-potential(w,sl)
    direct.hi <= ceiling_gain && return 1
    sm, rm = (sl+sh)/2, (rl+rh)/2
    @assert sm-sl == sh-sm && rm-rl == rh-rm
    z, l = successors(w,sm,rm)
    mid = payoff(sm)+point(rm)*potential(w,z.hi)+(point(1.)-point(rm))*potential(w,l.hi)-potential(w,sm)
    r, s = Interval(rl,rh), Interval(sl,sh)
    powlo, baselo = stability_factors(w,sl)
    powhi, basehi = stability_factors(w,sh)
    inclo, faclo = recall_factors(w,rh)
    inchi, fachi = recall_factors(w,rl)
    power, base = Interval(powlo.lo,powhi.hi), Interval(baselo.lo,basehi.hi)
    inc, fac = Interval(inclo.lo,inchi.hi), Interval(faclo.lo,fachi.hi)
    zp, lp = slope_range(w,Interval(zlo.lo,zhi.hi)), slope_range(w,Interval(llo.lo,lhi.hi))
    raw = base*fac
    ls = lapse_power*(base+lapse_factor)*fac/(point(1.)+s)
    lr = lapse_spacing*raw
    if raw.lo >= sh
        ls, lr = point(1.),point(0.)
    elseif raw.hi > sl
        ls, lr = Interval(min(1.,ls.lo),max(1.,ls.hi)),Interval(0.,lr.hi)
    end
    ds = payoff(1.)+r*zp*(point(1.)+success_power*power*inc/s)+
         (point(1.)-r)*lp*ls-point(w.slopes[segment(w,sl)])
    dr = Interval(potential(w,zlo.lo).lo,hi_success.hi)-Interval(potential(w,llo.lo).lo,hi_lapse.hi)-
         r*zp*power*spacing*(inc+point(1.))-(point(1.)-r)*lp*lr
    es, er = point(magnitude(ds))*(point(sh)-point(sm)),point(magnitude(dr))*(point(rh)-point(rm))
    (mid+es+er).hi <= ceiling_gain && return 1
    depth < 65 || error("Unverified interval at ($sm,$rm), harvest=$harvest, bound $(mid.hi)")
    if harvest || es.hi >= er.hi
        @assert sl < sm < sh
        return 1+limit_bound(w,sl,sm,rl,rh,harvest,depth+1)+limit_bound(w,sm,sh,rl,rh,harvest,depth+1)
    end
    @assert rl < rm < rh
    1+limit_bound(w,sl,sh,rl,rm,false,depth+1)+limit_bound(w,sl,sh,rm,rh,false,depth+1)
end

function lower_harvest_gain(w)
    divisions = 512
    grid = [ldexp(1+j/divisions,i) for i in 0:22 for j in 0:divisions-1]
    push!(grid,2.0^23)
    n = length(grid)
    success, lapse = zeros(Int,n),zeros(Int,n)
    probability, payout = zeros(n),zeros(n)
    for (i,s) in enumerate(grid)
        harvest = s >= 165000
        m = ceil(Int,20+22*cbrt(s)^2)
        r = harvest ? point(0.) : point(1.)/increasing(sqrt,point(1.)+curve*point(m)/point(s))
        z,l = successors(w,s,r.hi)
        success[i],lapse[i] = searchsortedlast(grid,z.lo),searchsortedlast(grid,l.lo)
        @assert 1 <= lapse[i] <= success[i] <= n
        probability[i],payout[i] = r.lo,harvest ? s : 0.
    end
    P = sparse(vcat(1:n,1:n),vcat(success,lapse),vcat(probability,1 .- probability),n,n)
    system = spdiagm(0=>ones(n))-P
    system[:,1] = ones(n)
    h = system \ payout
    h[1] = 0.
    lower = minimum(eachindex(grid)) do i
        r = point(probability[i])
        (point(payout[i])+r*point(h[success[i]])+(point(1.)-r)*point(h[lapse[i]])-point(h[i])).lo
    end
    @assert lower > 970738//10000
    println("Limiting harvest gain >= ",lower)
end

function certify_repair_times(w,target,age_at=(i,x)->max(20,ceil(Int,6*x)))
    # A nonnegative supersolution bounds the hitting time of the repair target.
    grid = [ldexp(1+j/64,i) for i in 0:8 for j in 0:63 if ldexp(1+j/64,i)<target]
    push!(grid,target)
    n = length(grid)
    from, to, prob = Int[],Int[],Float64[]
    for i in 1:n-1
        x = grid[i]
        age = age_at(i,x)
        @assert 1 <= age < 2^51
        r = point(1.)/increasing(sqrt,point(1.)+curve*point(age)/point(x))
        z,l = successors(w,x,r.hi)
        zi,li = searchsortedlast(grid,z.lo),searchsortedlast(grid,l.lo)
        @assert 1 <= li <= zi <= n
        append!(from,(i,i)); append!(to,(zi,li)); append!(prob,(r.lo,1-r.lo))
    end
    P = sparse(from,to,prob,n,n)
    time = 1.001 .* ((spdiagm(0=>ones(n))-P) \ vcat(ones(n-1),0.))
    @assert all(isfinite,time) && minimum(time)>=0 && time[n]==0.
    for i in 1:n-1
        j = 2*i-1
        r = point(prob[j])
        upper = point(1.)+r*point(time[to[j]])+(point(1.)-r)*point(time[to[j+1]])
        @assert upper.hi <= time[i]
    end
    grid, time
end

function certify_training_comparison(w,s,m,target,cap,claimed)
    _,time = certify_repair_times(w,target)
    @assert time[1]<cap
    r = point(1.)/increasing(sqrt,point(1.)+curve*point(m)/point(s))
    z,l = successors(w,s,r.hi)
    _, destination = successors(w,s,0.)
    @assert l.lo >= 1 && destination.hi <= target
    margin = r*(point(z.lo)-point(ceiling_gain))-point(s)-
             (point(1.)-r)*point(ceiling_gain)*point(time[1])
    @assert margin.lo > claimed
    println("At stability ",s,", training improves on immediate harvest by >= ",margin.lo)
end

function verify_limit()
    grid = [ldexp(1+j/32,i) for i in -6:top_octave-1 for j in 0:31]
    push!(grid,2.0^top_octave)
    integers = parse.(Int64,split(read(joinpath(@__DIR__,"fsrs_high_price_potential.txt"),String)))
    @assert length(grid)==length(integers) && issorted(integers) && all(x->0<=x<2^52,integers)
    values = Float64.(integers)./1024
    slopes = diff(values)./diff(grid)
    push!(slopes,1.01)
    w = Witness(grid,values,slopes,Dict(),Dict(),0,ceiling_gain)
    lower_harvest_gain(w)
    certify_training_comparison(w,50000.,28000,280.,25.,3580296//10000)
    certify_training_comparison(w,150000.,45000,420.,31.,30)
    T, k = point(16*last(grid)),point(last(slopes))
    B = maximum((point(y)-k*point(x)).hi for (x,y) in zip(grid,values))
    shift = point(max(0.,(point(B)-potential(w,T.lo)+k*T).hi))/T
    loss = lapse_factor*increasing(exp,lapse_spacing)*increasing(exp,(lapse_power-point(1.))*increasing(log,T))
    incr = growth*increasing(exp,(success_power-point(1.))*increasing(log,T))*increasing(exp,spacing-point(1.))
    @assert (k*(incr+loss-point(1.))+shift).hi <= 0
    @assert (point(1.)-k+k*loss+shift).hi <= 0
    _, protected = successors(w,first(grid),(point(1.)/increasing(sqrt,point(1.)+curve/point(first(grid)))).hi)
    @assert protected.lo >= first(grid)
    boxes = 0
    for i in -6:top_octave+3, j in 0:31
        sl, sh = ldexp(1+j/32,i),ldexp(1+(j+1)/32,i)
        boxes += limit_bound(w,sl,sh,0.,1.) + limit_bound(w,sl,sh,0.,0.,true)
    end
    println("Limiting harvest gain <= ",ceiling_gain,", verified on ",boxes," boxes and the exterior")
end

if abspath(PROGRAM_FILE) == @__FILE__
    verify_limit()
end
