"""showing quantum entanglement, bell state"""


from qiskit import QuantumCircuit
import matplotlib.pyplot as plt
from qiskit_aer import AerSimulator
from qiskit.visualization import plot_histogram


class QuantumBoard:
    def __init__(self, shots: int = 500) -> None:
        """storing core properties"""
        self.shots = shots
        self.simulator = AerSimulator()
        self.circuit = self._build_circuit()

    def _build_circuit(self) -> QuantumCircuit:
        """creating circuit and a hammard gate + 2qbit controlled NOT gate"""
        # 2 qbits 2 bits
        qc = QuantumCircuit(2, 2)
        # applying gate only to the 0 index qbit (first one)
        qc.h(0)
        # entangling qbit0 and qbit 1 with the cx condition
        qc.cx(0, 1)
        # measuring each qbit into a bit
        qc.measure([0, 1], [0, 1])
        return qc

    def run(self) -> dict[str, int]:
        """500 shot sim"""
        job = self.simulator.run(self.circuit, shots=self.shots)
        res = job.result()
        counts: dict[str, int] = res.get_counts()
        return counts

    def display(self, counts: dict[str, int]) -> None:
        """render everything"""
        self.circuit.draw("mpl")
        plot_histogram(counts)
        plt.show()


if __name__ == "__main__":
    board = QuantumBoard()
    counts = board.run()
    board.display(counts)
