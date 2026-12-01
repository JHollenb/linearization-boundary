"""Exhaustive bounded confluence enumeration with exact modular tests."""

from math import isqrt

import numpy as np
import sympy as sp

from common import finish, result

NAME = "exp12_confluence_primes"
SIEVE_LIMIT = 10**7
PIERPONT_LIMIT = 10**15
ARTIN = 0.37395581361920228805


def primes_up_to(limit):
    sieve = np.ones(limit+1,dtype=bool)
    sieve[:2] = False
    sieve[4::2] = False
    for d in range(3,isqrt(limit)+1,2):
        if sieve[d]:
            sieve[d*d::2*d] = False
    return [int(p) for p in np.flatnonzero(sieve)]


def pierpont_candidates(limit):
    pairs = {}
    two = 4
    a = 2
    while two<limit:
        smooth,b = two,0
        while smooth<limit:
            pairs[smooth+1] = (a,b)
            smooth *= 3
            b += 1
        a += 1
        two *= 2
    return dict(sorted(pairs.items()))


def primitive_roots_of_quadratic(p, factors):
    # For p == 3 modulo 4, two primitive roots would have square product,
    # incompatible with alpha*beta = -1. Split p == 1 modulo 4 survive this test.
    if p%4!=1 or p%5 not in (1,4):
        return []
    sqrt5 = int(sp.sqrt_mod(5,p))
    half = pow(2,-1,p)
    roots = sorted({(1+sqrt5)*half%p,(1-sqrt5)*half%p})
    if len(roots)==2 and all(pow(u,(p-1)//ell,p)!=1 for u in roots for ell in factors):
        return roots
    return []


def bases(p):
    return [b for b in range(1,21) if (b**3+2)%p==0 and b**3%(p-1)==0]


def interval_panel(primes,pierpont):
    split = eligible = both = 0
    good = {}
    for p in primes:
        split += int(p%5 in (1,4))
        if p%4!=1 or p%5 not in (1,4):
            continue
        eligible += 1
        exponents = pierpont.get(p)
        factors = ([2,3] if exponents[1] else [2]) if exponents is not None else sp.factorint(p-1)
        roots = primitive_roots_of_quadratic(p,factors)
        if roots:
            both += 1
            if exponents is not None:
                good[p] = {"roots":roots,"p_minus_1_exponents":exponents,"trait4_bases":bases(p)}
    return good,{
        "all_primes":len(primes),"split_mod_5":split,"joint_candidate_count":eligible,
        "both_primitive_count":both,"conditional_rate":both/eligible,
        "conditional_naive_artin_squared_rate":ARTIN**2,
        "conditional_naive_artin_squared_expected_hits":ARTIN**2*eligible,
    }


def run():
    candidates = pierpont_candidates(PIERPONT_LIMIT)
    large_primes = [p for p in candidates if sp.isprime(p)]
    small = primes_up_to(SIEVE_LIMIT)
    small_good,heuristic_small = interval_panel(small,candidates)
    large_good,heuristic_large = interval_panel(large_primes,candidates)
    rigid_candidates = {b:1+b**3//2 for b in range(2,21,2)}
    rigid_primes = {b:p for b,p in rigid_candidates.items() if p in large_primes}
    rigid_hits = {b:p for b,p in rigid_primes.items() if p in large_good}
    full = {p:row for p,row in large_good.items() if row["trait4_bases"]}
    measured = {
        "traits_1_to_3_up_to_10m":small_good,"pierpont_traits_1_to_3_up_to_1q":large_good,
        "traits_1_to_4_up_to_1q":full,"rigid_family_confluent":rigid_hits,
        "rigid_family_pierpont_primes":rigid_primes,
        "smallest_traits_1_to_3":min(small_good,default=None),
        "smallest_traits_1_to_4":min(full,default=None),
        "smallest_pierpont_conjunction":min(large_good,default=None),
        "smallest_rigid_conjunction":min(rigid_hits.values(),default=None),
        "pierpont_candidate_count":len(candidates),"pierpont_prime_count":len(large_primes),
        "all_primes_heuristic":heuristic_small,"pierpont_heuristic":heuristic_large,
    }
    residuals = {
        "sieve_prime_count":len(small)-664579,
        "shared_bound_discrepancies":len(set(small_good)^set(p for p in large_good if p<=SIEVE_LIMIT)),
        "conjunction_witness_failures":sum(
            (u*u-u-1)%p!=0 or pow(u,(p-1)//2,p)==1
            or (a_b["p_minus_1_exponents"][1]>0 and pow(u,(p-1)//3,p)==1)
            for p,a_b in large_good.items() for u in a_b["roots"]),
    }
    inputs = {"sieve_limit":SIEVE_LIMIT,"pierpont_limit":PIERPONT_LIMIT,"base_min":1,"base_max":20,
              "artin_constant":ARTIN,"p_minus_1_minimum_exponent_of_two":2}
    predictions = {"traits_1_to_3":"p=1+2^a*3^b, a>=2, p=+/-1 (mod 5), both quadratic roots primitive",
                   "trait_4":"B^3=-2 mod p and (p-1) divides B^3",
                   "rigid":"p=1+B^3/2 for an even B in range"}
    checks = {"sieve and Pierpont agreement":not any(residuals.values())}
    spec = {"109 satisfies all four traits and the rigid identity":109 in full and rigid_hits.get(6)==109,
            "bounded Trait 4 search covers its entire possible prime range":PIERPONT_LIMIT>20**3+1}
    return result(inputs,predictions,measured,residuals,checks,specification_assertions=spec,notes=[
        "All candidates are below 2^64. SymPy uses deterministic primality tests in this range.",
        "For Trait 4, p-1 divides B^3, hence p <= 20^3+1. The bounded base enumeration is therefore exhaustive for the stated base constraint.",
        "Artin squared is an illustrative independence baseline only. The roots multiply to -1 and the split and Pierpont conditions change the population.",
    ])


if __name__ == "__main__":
    raise SystemExit(finish(NAME,run))
