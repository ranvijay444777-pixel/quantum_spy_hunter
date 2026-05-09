from qiskit import QuantumCircuit
from qiskit_ibm_runtime import QiskitRuntimeService
from qiskit_ibm_runtime import SamplerV2 as Sampler
from qiskit.transpiler.preset_passmanagers import generate_preset_pass_manager
import random

service = QiskitRuntimeService(
    channel="ibm_quantum_platform"
)

backend = service.least_busy(
    simulator=False,
    operational=True
)

print("Using Backend:", backend.name)

sampler = Sampler(mode=backend)

pm = generate_preset_pass_manager(
    backend=backend,
    optimization_level=1
)

total_bits = 200

alice_bits = [
    random.randint(0, 1)
    for _ in range(total_bits)
]

alice_bases = [
    random.choice(["Z", "X"])
    for _ in range(total_bits)
]

eve_bases = [
    random.choice(["Z", "X"])
    for _ in range(total_bits)
]

bob_bases = [
    random.choice(["Z", "X"])
    for _ in range(total_bits)
]

eve_circuits = []

for i in range(total_bits):

    qc = QuantumCircuit(1)

    if alice_bits[i] == 1:
        qc.x(0)

    if alice_bases[i] == "X":
        qc.h(0)

    if eve_bases[i] == "X":
        qc.h(0)

    qc.measure_all()

    eve_circuits.append(qc)

eve_circuits_transpiled = pm.run(eve_circuits)

print("\nRunning Eve job (Job 1 of 2)...")

eve_job = sampler.run(
    eve_circuits_transpiled,
    shots=100
)

eve_results = eve_job.result()

print("Eve job complete.")

eve_measured = []

for i in range(total_bits):

    counts = eve_results[i].data.meas.get_counts()

    most_common = max(counts, key=counts.get)

    eve_measured.append(int(most_common))

bob_circuits = []

for i in range(total_bits):

    qc2 = QuantumCircuit(1)

    if eve_measured[i] == 1:
        qc2.x(0)

    if eve_bases[i] == "X":
        qc2.h(0)

    if bob_bases[i] == "X":
        qc2.h(0)

    qc2.measure_all()

    bob_circuits.append(qc2)

bob_circuits_transpiled = pm.run(bob_circuits)

print("\nRunning Bob job (Job 2 of 2)...")

bob_job = sampler.run(
    bob_circuits_transpiled,
    shots=100
)

bob_results = bob_job.result()

print("Bob job complete.")

bob_measured = []

for i in range(total_bits):

    counts = bob_results[i].data.meas.get_counts()

    most_common = max(counts, key=counts.get)

    bob_measured.append(int(most_common))

checked_bits = 0

errors = 0

for i in range(total_bits):

    if alice_bases[i] == bob_bases[i]:

        checked_bits += 1

        if alice_bits[i] != bob_measured[i]:

            errors += 1

print("FINAL RESULTS")


print("Total Bits Sent:", total_bits)

print("Checked Bits:", checked_bits)

print("Errors:", errors)

if checked_bits > 0:

    error_rate = (errors / checked_bits) * 100

    print("Error Rate:", round(error_rate, 2), "%")

    if error_rate > 15:

        print("\n⚠️ Possible Eavesdropping Detected")

    else:

        print("\n✅ Communication Appears Secure")