"""
showing quantum entanglement, bell state all on a real quantum circuit
which may be affected by interference
a transpiler is used to translate abstract high-level H and CNOT gates into
the native IBM specific gates and maps virtual qbits into physical ones
"""


from qiskit import QuantumCircuit
from qiskit.transpiler import generate_preset_pass_manager
import matplotlib.pyplot as plt
from qiskit.visualization import plot_histogram
from qiskit_ibm_runtime import QiskitRuntimeService
from qiskit_ibm_runtime import SamplerV2 as Sampler
from dotenv import load_dotenv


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
        # initialising IBM service
        load_dotenv()
        my_token = os.getenv("QISKIT_IBM_TOKEN")
        my_inst = os.getenv("QISKIT_IBM_INSTANCE")
        service = QiskitRuntimeService(channel="ibm_cloud",
                token=my_token,
                instance=my_inst)
        backend = service.least_busy(operational=True, simulator=False)
        print(backend.name)
        # transpiling the circuit
        pm = generate_preset_pass_manager(backend=backend, optimization_level=1)
        isa_circuit = pm.run(self.circuit)
        # extracting counts
        sampler = Sampler(mode=backend)
        # submit circuit inside a list
        job = sampler.run([isa_circuit], shots=self.shots)
        # wait for the job to be done live on the cloud
        res = job.result()
        counts = res[0].data.c.get_counts()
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
