
import cirq
import numpy as np

def build_model_circuit(angles):
    q0, q1, q2, q3 = cirq.LineQubit.range(4)
    circuit = cirq.Circuit()

    for q, th in zip([q0, q1, q2], angles):
        circuit.append(cirq.rx(th[0])(q))
        circuit.append(cirq.ry(th[1])(q))
        circuit.append(cirq.rz(th[2])(q))

    circuit.append(cirq.CNOT(q0, q1))
    circuit.append(cirq.CNOT(q1, q2))
    circuit.append(cirq.CNOT(q2, q3))

    circuit.append(cirq.measure(q3, key="m"))
    return circuit
