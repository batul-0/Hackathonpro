import gradio as gr
import math
from qiskit import QuantumCircuit
from qiskit_aer import AerSimulator
from qiskit import transpile

def quantum_energy_decision(solar_power, battery_level):
    # ---- Quantum Part ----
    qc = QuantumCircuit(2, 2)
    qc.ry((solar_power / 100) * math.pi, 0)
    qc.ry((battery_level / 100) * math.pi, 1)
    qc.measure([0, 1], [0, 1])

    simulator = AerSimulator()
    compiled = transpile(qc, simulator)
    result = simulator.run(compiled, shots=1024).result()
    counts = result.get_counts()

    # ---- Logical Decision Layer ----
    if solar_power >= 70 and battery_level <= 30:
        decision = "☀️ Use solar energy and store excess"
    elif solar_power > battery_level:
        decision = "☀️ Use solar energy directly"
    else:
        decision = "🔋 Use battery energy"

    return decision


custom_css = """
body {
    background: #f4f6f8;
}

.hero {
    width: 100%;
    background-image: url("https://images.unsplash.com/photo-1509391366360-2e959784a276");
    background-size: cover;
    background-position: center;
    padding: 80px 40px;
    border-radius: 20px;
    margin-bottom: 30px;
}

.overlay {
    background: rgba(0, 0, 0, 0.55);
    padding: 40px;
    border-radius: 16px;
    max-width: 900px;
    margin: auto;
    text-align: center;
}

.overlay h1 {
    font-size: 42px;
    font-weight: 800;
    color: #FFD700;
    text-shadow: 2px 2px 10px rgba(0,0,0,0.9);
    margin-bottom: 15px;
}

.overlay p {
    font-size: 18px;
    color: #ffffff;
    line-height: 1.6;
}

textarea {
    background: #ffffff !important;
    color: #111 !important;
    font-size: 17px;
    font-weight: 600;
    border-radius: 12px;
    border: 2px solid #FFD700;
}

button {
    background: linear-gradient(135deg, #FFD700, #FFA500) !important;
    color: black !important;
    font-weight: bold;
    font-size: 18px !important;
    border-radius: 30px !important;
    padding: 14px !important;
}
"""

with gr.Blocks(css=custom_css) as demo:

    gr.HTML("""
    <div class="hero">
        <div class="overlay">
            <h1>⚛️ Quantum Solar Energy Management</h1>
            <p>
            A quantum-inspired energy decision system addressing global energy shortages,
            with a special focus on Gaza facing electricity outages and infrastructure damage.
            </p>
        </div>
    </div>
    """)

    with gr.Row():
        solar = gr.Slider(0, 100, value=50, label="☀️ Solar Energy Availability (%)")
        battery = gr.Slider(0, 100, value=50, label="🔋 Battery Level (%)")

    output = gr.Textbox(
        label="⚡ System Decision",
        lines=6,
        placeholder="The quantum decision will appear here..."
    )

    run_btn = gr.Button("🚀 Run Quantum Decision")
    run_btn.click(quantum_energy_decision, [solar, battery], output)

demo.launch()
