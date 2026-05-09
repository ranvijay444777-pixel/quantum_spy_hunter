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

checked_bits = 0

errors = 0

alice_bits = [
    random.randint(0, 1)
    for _ in range(total_bits)
]

alice_bases = [
    random.choice(["Z", "X"])
    for _ in range(total_bits)
]

bob_bases = [
    random.choice(["Z", "X"])
    for _ in range(total_bits)
]

circuits = []

for i in range(total_bits):

    qc = QuantumCircuit(1)

    if alice_bits[i] == 1:
        qc.x(0)

    if alice_bases[i] == "X":
        qc.h(0)

    if bob_bases[i] == "X":
        qc.h(0)

    qc.measure_all()

    circuits.append(qc)

circuits_transpiled = pm.run(circuits)

print("\nRunning Job...")

job = sampler.run(
    circuits_transpiled,
    shots=100
)

results = job.result()

print("Job Complete.")

bob_results = []

for i in range(total_bits):

    counts = results[i].data.meas.get_counts()

    most_common = max(counts, key=counts.get)

    bob_results.append(int(most_common))

for i in range(total_bits):

    if alice_bases[i] == bob_bases[i]:

        checked_bits += 1

        if alice_bits[i] != bob_results[i]:

            errors += 1

print("FINAL RESULTS")


print("Total Bits Sent:", total_bits)

print("Checked Bits:", checked_bits)

print("Errors:", errors)

if checked_bits > 0:

    error_rate = (errors / checked_bits) * 100

    print("Error Rate:", round(error_rate, 2), "%")

    if error_rate > 15:

        print("\n⚠️ High Noise Detected")

    else:

        print("\n✅ Communication Appears Secure")