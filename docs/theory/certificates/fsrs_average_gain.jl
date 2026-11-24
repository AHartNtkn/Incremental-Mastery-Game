# Run with julia --startup-file=no docs/theory/certificates/fsrs_average_gain.jl.
# A fixed policy on a downward-rounded stability grid lower-bounds continuous FSRS.
using SparseArrays
using LinearAlgebra

function lower_review(stability, age, grid)
    s = BigFloat(stability)  # The grid is dyadic.
    root_lo = setrounding(BigFloat, RoundDown) do
        sqrt(1 + BigFloat(19)*age/(81*s))
    end
    root_hi, integral_denominator = setrounding(BigFloat, RoundUp) do
        sqrt(1 + BigFloat(19)*age/(81*s)), 1 + sqrt(1 + BigFloat(19)*(age+1)/(81*s))
    end
    recall_hi = setrounding(BigFloat, RoundUp) do
        1/root_lo
    end
    lapse_divisor_hi = setrounding(BigFloat, RoundUp) do
        exp((BigFloat(793)/10000)*log(BigFloat(10)))
    end
    setrounding(BigFloat, RoundDown) do
        deficit = 1-recall_hi
        # Positive factors and nonnegative logarithms permit lower endpoint evaluation.
        gain = exp(BigFloat(16474)/10000)
        power = exp(log(s)*(BigFloat(8633)/10000))
        success = s + gain*power*expm1((BigFloat(10461)/10000)*deficit)
        lapse_gain = (BigFloat(21072)/10000)/lapse_divisor_hi
        lapse = min(s, lapse_gain*expm1((BigFloat(3246)/10000)*log1p(s))*
                         exp((BigFloat(1587)/1000)*deficit))
        success_index = searchsortedlast(grid, Float64(success, RoundDown))
        lapse_index = searchsortedlast(grid, Float64(lapse, RoundDown))
        @assert 1 <= lapse_index <= success_index <= length(grid)
        probability = Float64(1/root_hi, RoundDown)
        area = Float64(2*BigFloat(age+1)/integral_denominator, RoundDown)
        (; success_index, lapse_index, probability, area)
    end
end

function review_age(s, price)
    if price == 5000
        s >= 2_200_000 && return ceil(Int, 35*s)
        return ceil(Int, 20 + 17*cbrt(s)^2 + 0.28*s)
    end
    @assert price == 100000
    s >= 195_000 && return ceil(Int, 215_000*s)
    return ceil(Int, 20 + 22*cbrt(s)^2)
end

function certify_gain(price, claimed)
    divisions = 512
    grid = [ldexp(1+j/divisions, i) for i in 0:23 for j in 0:divisions-1]
    push!(grid, 2.0^24)
    n = length(grid)
    ages = [review_age(s, price) for s in grid]
    rows = [lower_review(grid[i], ages[i], grid) for i in eachindex(grid)]

    # The floating-point linear solve only proposes a potential.
    prob = [r.probability for r in rows]
    next = vcat([r.success_index for r in rows], [r.lapse_index for r in rows])
    transition = sparse(vcat(1:n, 1:n), next, vcat(prob, 1 .- prob), n, n)
    system = spdiagm(0=>ones(n)) - transition
    system[:, 1] = Float64.(ages .+ 1)
    potential = system \ [r.area-price for r in rows]
    potential[1] = 0
    @assert all(isfinite, potential)

    lower = setrounding(BigFloat, RoundDown) do
        minimum(eachindex(grid)) do i
            r = rows[i]
            p = BigFloat(r.probability)
            # The dyadic p and its complement are represented exactly at 256 bits.
            @assert p > 0 && precision(p) >= 54 - exponent(p)
            next_value = p*BigFloat(potential[r.success_index]) +
                         (1-p)*BigFloat(potential[r.lapse_index])
            (BigFloat(r.area)-price + next_value-BigFloat(potential[i]))/(ages[i]+1)
        end
    end
    @assert lower > claimed
    println("price ", price, ", certified gain >= ", Float64(lower, RoundDown))
end

certify_gain(5000, 2049//10000)
certify_gain(100000, 4245//1000000)

# Reach an upper successor of the split-age candidate from the common floor.
function training_bounds()
    grid = [ldexp(1+j/128, i) for i in 0:19 for j in 0:127]
    push!(grid, 2.0^20)
    i = 1
    days = reviews = BigFloat(0)
    while grid[i] < 500_000
        age = max(20, ceil(Int, grid[i]))
        step = lower_review(grid[i], age, grid)
        @assert step.success_index > i
        # Restart at one on a virtual failure.
        days, reviews = setrounding(BigFloat, RoundUp) do
            (days+age+1)/step.probability, (reviews+1)/step.probability
        end
        i = step.success_index
    end
    println("training: expected days <= ", ceil(Int, days),
            ", expected reviews <= ", ceil(Int, reviews))
    @assert days < 30_000_000 && reviews < 16_000
end

training_bounds()
