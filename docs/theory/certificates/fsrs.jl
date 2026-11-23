# Run with julia docs/theory/certificates/fsrs.jl. Only Julia's standard library is needed.
# Intervals enclose the infinite-horizon optimum, for every stability in a bin.
struct Bounds
    lo::Float64
    hi::Float64
end
point(x) = Bounds(x, x)
decimal(x) = Bounds(Float64(BigFloat(x, RoundDown), RoundDown),
                    Float64(BigFloat(x, RoundUp), RoundUp))
plus(a,b) = Bounds(prevfloat(a.lo+b.lo), nextfloat(a.hi+b.hi))
minus(a,b) = Bounds(prevfloat(a.lo-b.hi), nextfloat(a.hi-b.lo))
# Products and quotients here have nonnegative true operands.
times(a,b) = Bounds(max(0.,prevfloat(a.lo*b.lo)), nextfloat(a.hi*b.hi))
divide(a,b) = Bounds(max(0.,prevfloat(a.lo/b.hi)), nextfloat(a.hi/b.lo))
unit(a) = Bounds(clamp(a.lo,0.,1.), clamp(a.hi,0.,1.))

# Apply a monotone increasing function with MPFR-directed rounding.
function increasing(f,a)
    lo = setrounding(BigFloat,RoundDown) do
        Float64(f(BigFloat(a.lo)), RoundDown)
    end
    hi = setrounding(BigFloat,RoundUp) do
        Float64(f(BigFloat(a.hi)), RoundUp)
    end
    Bounds(lo, hi)
end

struct Review
    recall::Bounds
    success::UnitRange{Int}
    failure::UnitRange{Int}
end

function review_table(capped)
    bins_per_octave = 512
    max_age = 180
    grid = [ldexp(1+j/bins_per_octave,k) for k in -9:12 for j in 0:bins_per_octave-1]
    push!(grid,2.0^13)
    n = length(grid)-1
    # Bin 1 and bin n+2 are exterior. Closed interior bins can share endpoints.
    function cells(a)
        first = searchsortedlast(grid,a.lo)+1
        last = max(first, searchsortedfirst(grid,a.hi))
        first:last
    end
    # Cache monotone functions on [0,1]. Bracket each gap by binary endpoints.
    m = 2^18
    growth = [increasing(expm1,times(decimal("1.0461"),point(j/m))) for j in 0:m]
    lapse = [increasing(exp,times(decimal("1.587"),point(j/m))) for j in 0:m]
    gain = times(point(10),increasing(exp,decimal("1.6474"))) # difficulty 1
    exponent = minus(point(1),decimal("0.1367"))
    curve = divide(point(19),point(81))
    table = Matrix{Review}(undef,max_age+1,n)
    for i in 1:n
        s = Bounds(grid[i],grid[i+1])
        logs = increasing(log,s)
        products = [x*y for x in (logs.lo,logs.hi) for y in (exponent.lo,exponent.hi)]
        power = increasing(exp,Bounds(prevfloat(minimum(products)),nextfloat(maximum(products))))
        sb = times(gain,power)
        fb = times(decimal("2.1072"),increasing(expm1,times(decimal("0.3246"),increasing(log1p,s))))
        for e in 0:max_age
            y = plus(point(1),divide(times(curve,point(e)),s))
            r = e==0 ? point(1) : unit(divide(point(1),Bounds(prevfloat(sqrt(y.lo)),nextfloat(sqrt(y.hi)))))
            gap = unit(minus(point(1),r))
            j = floor(Int,gap.lo*m)+1
            k = ceil(Int,gap.hi*m)+1
            ss = e==0 ? s : plus(s,times(sb,Bounds(growth[j].lo,growth[k].hi)))
            sf = times(fb,Bounds(lapse[j].lo,lapse[k].hi))
            capped && (sf=Bounds(min(s.lo,sf.lo),min(s.hi,sf.hi)))
            table[e+1,i] = Review(r,cells(ss),cells(sf))
        end
    end
    grid,table
end

# Endpoints bound p*a + (1-p)*b for each fixed p. All inputs are nonnegative.
mixlo(p,a,b) = max(0.,prevfloat(prevfloat(p*a)+prevfloat(prevfloat(1-p)*b)))
mixhi(p,a,b) = nextfloat(nextfloat(p*a)+nextfloat(nextfloat(1-p)*b))

function gaps(grid,table,β,π,initial,ages)
    max_age,n = size(table)
    max_age -= 1
    cell = searchsortedlast(grid,initial.lo)+1
    @assert cell==searchsortedlast(grid,initial.hi)+1
    # Only reset-state values V(s,0) recur after exercise. At the start of
    # each sweep they are bracketed by lower and upper. Within a sweep, rest
    # continues to the next age in the same bin. At age max_age+1 the universal
    # bounds also cover any first review after that age, including perpetual rest.
    ceiling = nextfloat(1/prevfloat(1-β.hi))
    lower = zeros(n+2)
    upper = fill(ceiling,n+2)
    next_lower = copy(lower)
    next_upper = copy(upper)
    answers = Dict{Int,Bounds}()
    sweeps = 20
    for sweep in 1:sweeps
        for i in 1:n
            rest_lower,rest_upper = 0.,ceiling
            for e in max_age:-1:0
                t = table[e+1,i]
                sl = minimum(@view lower[t.success])
                su = maximum(@view upper[t.success])
                fl = minimum(@view lower[t.failure])
                fu = maximum(@view upper[t.failure])
                # A linear expectation attains each endpoint at an endpoint of p.
                p = sl>=fl ? t.recall.lo : t.recall.hi
                q = su>=fu ? t.recall.hi : t.recall.lo
                active = minus(times(β,Bounds(mixlo(p,sl,fl),mixhi(q,su,fu))),π)
                passive = times(β,Bounds(rest_lower,rest_upper))
                if sweep==sweeps && i+1==cell && e in ages
                    answers[e] = minus(active,passive)
                end
                rest_lower = max(0.,prevfloat(t.recall.lo+max(active.lo,passive.lo)))
                rest_upper = min(ceiling,nextfloat(t.recall.hi+max(active.hi,passive.hi)))
            end
            next_lower[i+1],next_upper[i+1] = rest_lower,rest_upper
        end
        lower,next_lower = next_lower,lower
        upper,next_upper = next_upper,upper
    end
    [answers[e] for e in ages]
end

function check(grid,table,β,π,s,ages,signs)
    results = gaps(grid,table,decimal(β),decimal(π),decimal(s),ages)
    for (e,sign,x) in zip(ages,signs,results)
        println("beta=$β price=$π s=$s age=$e advantage in [$(x.lo), $(x.hi)]")
        @assert sign==1 ? x.lo>0 : x.hi<0
    end
end

function main()
    println("Raw FSRS-4.5")
    grid,table = review_table(false)
    check(grid,table,"0.9","3.5","0.09",[1,3],[1,-1])
    check(grid,table,"0.95","5.4","0.24555",[1],[-1])
    check(grid,table,"0.95","6.9","0.24555",[1],[1])
    println("FSRS-4.5 with failure stability capped at current stability")
    grid,table = review_table(true)
    check(grid,table,"0.49","0.5127","0.011",[1,2],[1,-1])
    check(grid,table,"0.95","5.3","0.305",[1],[-1])
    check(grid,table,"0.95","6.9","0.305",[1],[1])
end
if abspath(PROGRAM_FILE)==@__FILE__
    main()
end
