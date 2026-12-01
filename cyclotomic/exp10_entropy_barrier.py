"""Conditional Fourier entropies for the two-copy transform and norm tags."""

from collections import Counter
from itertools import combinations_with_replacement, product
from math import factorial, log2

import numpy as np
from scipy.fft import fft, fftn, ifft
from scipy.special import logsumexp, xlogy

from common import finish, negacyclic, result

NAME = "exp10_entropy_barrier"
TOL = 1e-12
WIDTHS = (0.5, 1.0, 2.0, 4.0)
Q_VALUES = (3, 5, 13, 17)


def centered_square(value, q):
    return ((value + q//2) % q - q//2)**2


def entropy_metrics(p):
    return np.array([-xlogy(p,p).sum()/np.log(2), -np.log2(np.sum(p*p)), -np.log2(np.max(p))])


def entropy_row(p, bound):
    return np.r_[entropy_metrics(p),bound]


def pure_row(amplitudes):
    c = amplitudes/np.linalg.norm(amplitudes)
    transformed = fft(c,norm="ortho")
    probabilities = abs(transformed)**2
    corr = ifft(abs(fft(c))**2)
    fourth_residual = abs(np.sum(probabilities**2)-np.sum(abs(corr)**2)/len(c))
    bound = log2(len(c))-2*log2(float(np.sum(abs(c))))
    return entropy_row(probabilities,bound),float(fourth_residual)


def ordering_defect(values):
    return max(0.0,float(np.max(values[...,1:]-values[...,:-1])))


def gaussian_amplitudes(energies,s):
    logs = -np.asarray(energies,dtype=float)/(2*s*s)
    return np.exp(logs-0.5*logsumexp(2*logs))


def slice_energies(q, a, vectors):
    inverse = pow(2,-1,q)
    return (centered_square(inverse*(a+vectors),q).sum(axis=-1),
            centered_square(inverse*(a-vectors),q).sum(axis=-1))


def orthogonal_tag_spectrum(q, dimension, first, second, widths, equal_only=False):
    """Sector weights sum incoherently. Every sector is a normalized indicator."""
    pairs = np.column_stack((first,second))
    tags, assignments, counts = np.unique(pairs,axis=0,return_inverse=True,return_counts=True)
    allowed = tags[:,0]==tags[:,1] if equal_only else np.ones(len(tags),dtype=bool)
    # Exact sector counts and max support remain meaningful even when Gaussian
    # tails round to zero in the double-precision probability arrays.
    selected = np.flatnonzero(allowed)
    size = q**dimension
    logs = np.array([np.log(counts[selected])-tags[selected].sum(axis=1)/(s*s) for s in widths])
    normalizers = logsumexp(logs,axis=1)
    weights = np.exp(logs-normalizers[:,None])
    probability = np.zeros((len(widths),size))
    weighted_shell_entropy = np.zeros(len(widths))
    for start in range(0,len(selected),16):
        indices = selected[start:start+16]
        mask = assignments[None,:]==indices[:,None]
        amplitudes = mask/np.sqrt(counts[indices,None])
        transforms = fftn(amplitudes.reshape((len(indices),)+(q,)*dimension),
                          axes=tuple(range(1,dimension+1)),norm="ortho")
        sectors = abs(transforms.reshape(len(indices),size))**2
        batch = weights[:,start:start+len(indices)]
        probability += batch @ sectors
        weighted_shell_entropy -= batch @ (xlogy(sectors,sectors).sum(axis=1)/np.log(2))
    return probability,weights,counts[selected],normalizers,weighted_shell_entropy


def one_coordinate(q,s,phase):
    pair_amplitudes = gaussian_amplitudes(centered_square(np.arange(q),q),s)
    values, masses, fourth = [],[],[]
    for a in range(q):
        b = np.arange(q)
        inverse = pow(2,-1,q)
        u,v = inverse*(a+b)%q,inverse*(a-b)%q
        c = (np.exp(2j*np.pi*2*a*b/q)/q if phase else pair_amplitudes[u]*pair_amplitudes[v])
        row,residual = pure_row(c)
        values.append(row)
        masses.append(float(np.vdot(c,c).real))
        fourth.append(residual)
    return np.array(values),np.array(masses),max(fourth)


def multiplicity(point):
    m = factorial(len(point))*2**sum(value!=0 for value in point)
    for count in Counter(point).values():
        m //= factorial(count)
    return m


def tagged_sweep(q,r,widths):
    dimension = 2*r
    full = r==1 or q<=5
    # Signs and coordinate permutations act on a and b together and preserve
    # both energies, since division by i is a signed permutation of v.
    points = (combinations_with_replacement(range(q//2+1),dimension) if full else [(0,)*dimension])
    vectors = np.indices((q,)*dimension,dtype=np.int16).reshape(dimension,-1).T
    sums = np.zeros((len(widths),5))
    total_mass = np.zeros(len(widths))
    minimum_chain = 0.0
    concavity_error = 0.0
    support_error = 0.0
    normalization_error = 0.0
    rows = 0
    covered = 0
    one_copy_log_Z = np.array([dimension*logsumexp(-centered_square(np.arange(q),q)/(s*s)) for s in widths])
    for a in points:
        first,second = slice_energies(q,np.array(a),vectors)
        p,w,counts,Z,shell_entropy = orthogonal_tag_spectrum(q,dimension,first,second,widths)
        support_bounds = np.log2(q**dimension/counts)
        # In each Gaussian norm sector, all pre-Fourier magnitudes are equal,
        # so its l1 bound equals its support bound.
        shannon_bound = w@support_bounds
        mixture_min_bound = -np.log2(w@(counts/q**dimension))
        metrics = np.array([entropy_metrics(row) for row in p])
        values = np.c_[metrics,mixture_min_bound,shannon_bound]
        minimum_chain = max(minimum_chain,ordering_defect(values[:,:4]))
        concavity_error = max(concavity_error,float(np.max(shell_entropy-metrics[:,0])))
        support_error = max(support_error,float(np.max(shannon_bound-shell_entropy)))
        normalization_error = max(normalization_error,float(np.max(abs(p.sum(axis=1)-1))))
        count = multiplicity(a) if full else 1
        mass = count*np.exp(Z-2*one_copy_log_Z)
        sums += mass[:,None]*values
        total_mass += mass
        covered += count
        rows += 1
    return {
        "scope":"all A by signed-permutation orbits" if full else "central slice A=0",
        "rows_evaluated":rows,"first_register_outcomes_covered":covered,
        "metrics":(sums/total_mass[:,None]).tolist(),"mass_covered":total_mass.tolist(),
        "maximum_chain_defect":minimum_chain,"maximum_concavity_defect":concavity_error,
        "maximum_support_bound_defect":support_error,"maximum_normalization_error":normalization_error,
    }


def dyadic(q,r):
    n = 2
    zeta = (0,1)
    solutions = []
    for v in product(range(q),repeat=n):
        zv = negacyclic(zeta,v,q)
        u = tuple(-x%q for x in zv)
        a = tuple((x+y)%q for x,y in zip(u,zv))
        b = tuple((x-y)%q for x,y in zip(u,zv))
        if not any(a+b):
            solutions.append([list(u),list(v)])
    return {"rank_one_kernel":solutions,"kernel_size":len(solutions)**r,"prediction":2**(n*r),
            "image_size":q**(2*n*r)//len(solutions)**r}


def run():
    inputs = {"odd_moduli":Q_VALUES,"n":2,"ranks":[1,2],"widths":WIDTHS,
              "dyadic_moduli":[4,8],"amplitude":"exp(-norm_squared/(2*s^2))",
              "duplicate_aliases":{"F_5[i]":"same as Z_5[X]/(X^2+1)"}}
    predictions = {
        "pure":"H1 >= H2 >= Hinf >= log2(M)-2*log2(l1)",
        "tagged":"Shannon >= weighted shell entropy >= weighted shell sparsity bound",
        "zero_entropy":"a single Fourier character on every positive-mass first-register slice",
        "fourth_moment":"sum_y p(y)^2 = sum_d |sum_b c(b+d)*conjugate(c(b))|^2 / M",
    }
    measured,residuals,checks,spec = {},{},{},{}
    for q,r in product(Q_VALUES,(1,2)):
        key = f"{q}/{r}"
        phase,real,errors = [],[],[]
        for s in WIDTHS:
            for use_phase,output in ((True,phase),(False,real)):
                metrics,mass,fourth = one_coordinate(q,s,use_phase)
                output.append((2*r*(mass@metrics)).tolist())
                errors.append(max(ordering_defect(metrics),fourth,abs(float(mass.sum())-1)))
        tagged = tagged_sweep(q,r,WIDTHS)
        is_full = tagged["first_register_outcomes_covered"]==q**(2*r)
        residuals[key] = {
            "pure_max":float(max(errors)),
            "phase_entropy_max":float(max(abs(x[0]) for x in phase)),
            "tagged_chain":tagged["maximum_chain_defect"],"tagged_concavity":tagged["maximum_concavity_defect"],
            "tagged_shell":tagged["maximum_support_bound_defect"],"tagged_normalization":tagged["maximum_normalization_error"],
        }
        if is_full:
            residuals[key]["tagged_mass"] = max(abs(x-1) for x in tagged["mass_covered"])
        measured[key] = {"M":q**(2*r),"phase":phase,"untagged":real,"tagged":tagged}
        checks[f"FFT, correlation and slice mechanics/{key}"] = max(residuals[key].values())<TOL
        spec[f"quadratic phases give point masses and Gaussian tags preserve uncertainty/{key}"] = (
            residuals[key]["phase_entropy_max"]<TOL and all(row[0]>0 and row[4]>0 for row in tagged["metrics"]))
    for q,r in product((4,8),(1,2)):
        key = f"dyadic/{q}/{r}"
        row = dyadic(q,r)
        measured[key] = row
        residuals[key] = {"kernel_count":row["kernel_size"]-row["prediction"]}
        checks[key] = not residuals[key]["kernel_count"]
        spec[f"dyadic transform fails to be a permutation/{q}/{r}"] = row["kernel_size"]>1
    uniform = np.ones(5)
    phase_scrambled = np.array([-1,1,1,1,1])
    flat, _ = pure_row(uniform)
    scrambled, _ = pure_row(phase_scrambled)
    measured["zero_entropy_witness"] = {
        "constant_phase_metrics":flat.tolist(),"noncharacter_phase_metrics":scrambled.tolist(),
    }
    spec["constant magnitudes alone permit nonzero entropy"] = bool(
        abs(flat[0])<TOL and abs(scrambled[3])<TOL and scrambled[0]>0)
    return result(inputs,predictions,measured,residuals,checks,specification_assertions=spec,notes=[
        "Metrics order: H1, H2, Hinf, L1 power bound, and (tagged only) the average of the shell bounds.",
        "For the mixture metric the L1 power bound is -log2 of the average shell support fraction. The stronger average log bound is asserted for Shannon only.",
        "The fourth moment uses the squared magnitude of the periodic autocorrelation. All untagged and phase aggregate values use exact tensor factorization with double-precision FFTs on each coordinate.",
        "Rank-two tagged q=13 and 17 report the exact central slice only. The other tag rows cover all first-register outcomes by signed-permutation symmetry.",
    ])


if __name__ == "__main__":
    raise SystemExit(finish(NAME,run))
