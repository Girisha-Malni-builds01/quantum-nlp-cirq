
import numpy as np
import cirq

def measure_expectation(circuit):
    sim = cirq.Simulator()
    result = sim.run(circuit, repetitions=1000)
    counts = result.histogram(key="m")
    p0 = counts.get(0, 0) / 1000
    return 2*p0 - 1

def angle_from_expectation(exp):
    return np.arccos(np.clip(exp, -1, 1))
