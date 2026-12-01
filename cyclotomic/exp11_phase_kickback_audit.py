"""One-query additive kickback and controlled experiments with tagged copies."""

from itertools import combinations_with_replacement, product

import numpy as np
from scipy.fft import fft
from scipy.linalg import eigvalsh
from scipy.special import logsumexp

from common import finish, result
from exp6_bridge1_gram_linearization import PhaseSpace, q_matrix, ring_form
from exp10_entropy_barrier import (
    centered_square, entropy_metrics, gaussian_amplitudes, multiplicity,
    orthogonal_tag_spectrum, slice_energies,
)

NAME = "exp11_phase_kickback_audit"
ORACLE_TOL = 1e-15
TOL = 1e-12


def query_phase(space, Q):
    q,n,r,M = space.q,space.n,space.r,space.size
    output = np.array([ring_form(u.tolist(),u.tolist(),Q,n,q,False) for u in space.vectors])
    ancilla_labels = np.indices((q,)*n,dtype=np.int64).reshape(n,-1).T
    digits = q**np.arange(n-1,-1,-1)
    eigenstate = space.root[(-n*ancilla_labels[:,0])%q]/np.sqrt(q**n)
    source_labels = (ancilla_labels[None,:,:]-output[:,None,:])%q @ digits
    joint = eigenstate[source_labels]/np.sqrt(M)
    prepared = joint@eigenstate.conj()
    target = space.root[space.phases]/np.sqrt(M)
    residual = float(np.linalg.norm(joint-target[:,None]*eigenstate))
    # Normalize only for the fidelity observable. Factorization residuals
    # retain the raw scale, including any norm error in the prepared state.
    overlap = abs(np.vdot(prepared,target))/(np.linalg.norm(prepared)*np.linalg.norm(target))
    fidelity = float(np.clip(overlap**2,0,1))
    outcomes,graph = space.transformed("zeta",amplitudes=prepared)
    recovery = space.recover(outcomes)
    return target,{
        "one_query_fidelity":fidelity,"one_query_joint_residual":residual,
        "ancilla_dimension":q**n,"two_query_graph":graph,"recovery":recovery,
    }


def tagged_readout(space,s):
    q = space.q
    dimension = space.d
    log_Z = dimension*logsumexp(-centered_square(np.arange(q),q)/(s*s))
    outputs = {}
    for equal_only in (False,True):
        entropy_numerator = mass = error = 0.0
        for a in combinations_with_replacement(range(q//2+1),dimension):
            first,second = slice_energies(q,np.array(a),space.vectors)
            p,_,_,Z,_ = orthogonal_tag_spectrum(q,dimension,first,second,[s],equal_only)
            weight = multiplicity(a)*float(np.exp(Z[0]-2*log_Z))
            mass += weight
            entropy_numerator += weight*entropy_metrics(p[0])[0]
            error = max(error,abs(float(p[0].sum())-1))
        outputs["equal_tags" if equal_only else "direct"] = {
            "success_probability":mass,"conditional_entropy_bits":float(entropy_numerator/mass),
            "max_spectrum_normalization_error":error,
        }
    direct,equal = outputs["direct"],outputs["equal_tags"]
    return {
        "two_copies":outputs,
        "four_copies_independent_pairs":{
            "direct_success_probability":1.0,
            "direct_joint_entropy_bits":2*direct["conditional_entropy_bits"],
            "both_equal_tag_filters_success_probability":equal["success_probability"]**2,
            "equal_tag_joint_entropy_bits":2*equal["conditional_entropy_bits"],
        },
    }


def conversion_audit(space, target, s):
    energies = centered_square(space.vectors,space.q).sum(axis=1)
    tags,sectors = np.unique(energies,return_inverse=True)
    model = gaussian_amplitudes(energies,s)
    tagged = model[:,None]*(sectors[:,None]==np.arange(len(tags)))
    phase = space.root[(space.n*tags)%space.q]
    tag_fft = fft(tagged*phase,axis=1,norm="ortho")
    rho_before = tagged@tagged.T
    rho_after = tag_fft@tag_fft.conj().T
    trace_invariance = float(np.max(abs(rho_before-rho_after)))
    distance = float(np.sum(abs(eigvalsh(rho_after-np.outer(target,target.conj()))))/2)
    fidelity = float(np.vdot(target,rho_after@target).real)
    erased = tag_fft[:,0]
    postselection = float(np.vdot(erased,erased).real)
    erased /= np.sqrt(postselection)
    filtered_fidelity = float(np.clip(abs(np.vdot(target,erased))**2,0,1))
    envelope_cap = float(np.sum(abs(erased))**2/len(erased))
    _,filtered_readout = space.transformed("zeta",amplitudes=erased)
    return {
        "tag_count":len(tags),"tag_phase_alpha":1,
        "unread_tag_fidelity":fidelity,"unread_tag_trace_distance":distance,
        "tag_unitary_invariance_residual":trace_invariance,
        "tag_fourier_zero_postselection_probability":postselection,
        "tag_fourier_zero_fidelity":filtered_fidelity,
        "tag_fourier_zero_trace_distance":float(np.sqrt(1-filtered_fidelity)),
        "tag_fourier_zero_two_copy_conditional_entropy_bits":filtered_readout["conditional_entropy_bits"],
        "fixed_envelope_any_phase_fidelity_ceiling":envelope_cap,
    }


def run():
    cases = {}
    inputs = {"cases":cases,"tagged_gaussian_width":1.0,"copy_counts":[2,4],
              "oracle_extension":"translation z -> z+u^T Q u on full additive register"}
    predictions = {"phase_kickback":"one query on a Fourier eigenstate",
                   "unread_tag":"invariant under tag-only phase and Fourier transform",
                   "four_copy_protocol":"independent two-copy pairs, filter both for equal-tag success"}
    measured,residuals,checks,spec = {},{},{},{}
    for q,r in product((3,5),(1,2)):
        key = f"{q}/{r}"
        Q = q_matrix([[(1,1)]] if r==1 else [[1,(0,1)],[(0,1),0]],2,q)
        cases[key] = {"q":q,"n":2,"r":r,"Q":Q}
        space = PhaseSpace(2,q,Q)
        target,positive = query_phase(space,Q)
        readout = tagged_readout(space,1.0)
        conversion = conversion_audit(space,target,1.0)
        row = {"coherent_oracle":positive,"tagged_readout":readout,"tag_only_conversion":conversion}
        measured[key] = row
        residuals[key] = {
            "oracle_fidelity_gap":1-positive["one_query_fidelity"],
            "joint_oracle_residual":positive["one_query_joint_residual"],
            "graph_vector_residual":positive["two_query_graph"]["vector_residual"],
            "tag_invariance_residual":conversion["tag_unitary_invariance_residual"],
            "exact_Q_residual":positive["recovery"]["exact_matrix_residual"],
        }
        checks[f"kickback factorization, graph and unread tag mechanics/{key}"] = (
            residuals[key]["oracle_fidelity_gap"]<ORACLE_TOL and max(residuals[key].values())<TOL
            and abs(readout["two_copies"]["direct"]["success_probability"]-1)<TOL
            and all(v["max_spectrum_normalization_error"]<TOL for v in readout["two_copies"].values()))
        spec[f"two-query graph/{key}"] = (
            positive["two_query_graph"]["conditional_entropy_bits"]<TOL
            and positive["recovery"]["exact_matrix_residual"]==0)
        spec[f"tag controls and envelope limit/{key}"] = (
            0<readout["two_copies"]["equal_tags"]["success_probability"]<1
            and readout["two_copies"]["equal_tags"]["conditional_entropy_bits"]>0
            and conversion["unread_tag_fidelity"]<1 and conversion["unread_tag_trace_distance"]>0
            and conversion["tag_fourier_zero_two_copy_conditional_entropy_bits"]>0
            and conversion["tag_fourier_zero_fidelity"]<=conversion["fixed_envelope_any_phase_fidelity_ceiling"]+TOL)
    return result(inputs,predictions,measured,residuals,checks,specification_assertions=spec,notes=[
        "Phase kickback uses a query to a supplied additive oracle. No inverse query is needed because the Fourier eigenstate separates.",
        "A local unitary on unread tags cannot change the reduced state. Fourier-zero postselection erases tags probabilistically and preserves the nonuniform magnitude envelope.",
        "The toy squared-norm function is computable from its explicit labels. Erasing a known toy tag and preparing an unknown Gram-phase oracle are different operations.",
        "Four copies are tested under the specified independent pairing. This places no bound on arbitrary joint operations or the actual Paper 1 state.",
    ])


if __name__ == "__main__":
    raise SystemExit(finish(NAME,run))
