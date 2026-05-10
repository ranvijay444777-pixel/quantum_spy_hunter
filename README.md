
# 🕵️ Quantum Spy Hunter — BB84 QKD on Real Quantum Hardware

A simulation of the **BB84 Quantum Key Distribution protocol** built with Qiskit and executed on real IBM Quantum hardware. This project demonstrates how the laws of physics — not mathematics — can detect an eavesdropper.

---

## 🌐 What This Project Does

In classical communication, a spy can intercept a message silently. No trace. No detection.

In quantum communication, that's impossible.

When a spy (Eve) tries to intercept a quantum message, she must measure the qubits to read them. But measurement disturbs the quantum state. That disturbance shows up as errors — and those errors expose her.

This project simulates that exact scenario:
- Alice sends 200 qubits to Bob
- Eve intercepts and re-measures each qubit
- Alice and Bob compare their shared key
- If errors exceed the threshold → spy detected

---

## ⚛️ The BB84 Protocol

BB84 was invented in 1984 by Charles Bennett and Gilles Brassard. It is the foundation of quantum cryptography.

**How it works:**
- Alice encodes each bit using a randomly chosen basis — Z (rectilinear) or X (diagonal)
- Bob measures each qubit using his own randomly chosen basis
- After transmission, Alice and Bob publicly compare their bases — not their results
- They keep only the bits where both used the same basis → this becomes the shared secret key
- If Eve intercepted any qubits, her wrong basis guesses introduce detectable errors

**Why it works:**

Classical encryption relies on computational hardness — a powerful enough computer could crack it. BB84's security comes from the laws of physics. A spy cannot measure a qubit without disturbing it. That disturbance is measurable. Security at a fundamental level.

---

## ⚙️ Implementation

### Stack
- Python
- Qiskit
- Qiskit IBM Runtime
- IBM Quantum — ibm_fez backend

### How Eve is modelled

Eve intercepts each qubit between Alice and Bob. She randomly guesses a basis to measure it, then reconstructs and resends the qubit to Bob based on her result. Because she doesn't know Alice's basis, she guesses wrong 50% of the time — introducing errors that Alice and Bob can detect.

### Optimisation

All circuits are batched into just two jobs:
- **Job 1** — all Eve circuits sent together
- **Job 2** — all Bob circuits sent together (built after Eve's results arrive)

This reduces queue wait time dramatically compared to submitting one job per qubit.

---

## 🔬 Quantum Circuit

The circuit below shows one complete BB84 exchange.
Alice sends bit 1 in Z basis → Eve intercepts in X basis → Eve resends → Bob measures in X basis.

![Quantum Circuit](graphs&circuit/Quantum_circuit.png)

Alice sent **1**, Bob received **0** → error introduced by Eve's wrong basis guess.

---

## 📊 Results

Executed on **ibm_fez** — real quantum hardware.

| Scenario | Bits Sent | Checked Bits | Errors | Error Rate |
|---|---|---|---|---|
| Without Eve | 200 | 92 | 0 | 0.0% |
| With Eve | 200 | 105 | 23 | 21.9% |

The theoretical error rate introduced by Eve is **25%**.
The result of 21.9% is consistent with this, with minor variation due to hardware noise.

![Results Graph](graphs&circuit/bb84_results.png)

**Raw terminal output — Without Eve:**

![Without Eve](results/result_without_spy.png)

**Raw terminal output — With Eve:**

![With Eve](results/result_with_spy.png)

---

## 🔐 Key Formulas

**Quantum Bit Error Rate:**

$$\text{QBER} = \frac{\text{Error Bits}}{\text{Checked Bits}} \times 100\%$$

**Spy Detection Probability:**

$$P(\text{detection}) = 1 - (0.75)^n$$

Where n = number of checked bits. With 23 error bits in this run, the probability of Eve going undetected was essentially 0%.

---

## 🚀 How to Run

**1. Install dependencies:**
```bash
pip install qiskit qiskit-aer qiskit-ibm-runtime
```

**2. Save your IBM Quantum credentials:**
```python
from qiskit_ibm_runtime import QiskitRuntimeService
QiskitRuntimeService.save_account(channel="ibm_quantum", token="YOUR_API_TOKEN")
```

**3. Run with Eve:**
```bash
python src/bb84_with_eve.py
```

**4. Run without Eve:**
```bash
python src/bb84_without_eve.py
```

---

## 💡 Key Insight

> In quantum systems, measuring information disturbs it.
> A spy cannot listen without leaving a trace.
> And that trace is written in the error rate.

This is not clever encryption. This is physics.

---

## 🔭 Next Steps

- Add noise mitigation to separate hardware noise from eavesdropping errors
- Scale to larger bit counts and compare across IBM backends
- Implement privacy amplification to strengthen the final key

---

## 🛠️ Built With

- [Qiskit](https://qiskit.org/) — IBM's open-source quantum computing SDK
- [IBM Quantum](https://quantum.ibm.com/) — Real quantum hardware
- Python 3