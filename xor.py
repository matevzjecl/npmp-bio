import grn
from test_helpers import ensure_input, ensure_species, simulate_sequence_and_check

def add_xor(
    g,
    X1: str,
    X2: str,
    out: str,
    alpha: float = 10.0,
    Kd: float = 5.0,
    n: float = 2.0,
    out_init: float = 0.1,
) -> str:
    ensure_input(g, X1)
    ensure_input(g, X2)
    ensure_species(g, out, out_init)

    g.add_gene(
        alpha,
        regulators=[
            {"name": X1, "type": -1, "Kd": Kd, "n": n}, 
            {"name": X2, "type": 1,  "Kd": Kd, "n": n}
        ],
        products=[{"name": out}],
    )

    g.add_gene(
        alpha,
        regulators=[
            {"name": X1, "type": 1,  "Kd": Kd, "n": n}, 
            {"name": X2, "type": -1, "Kd": Kd, "n": n}
        ],
        products=[{"name": out}],
    )

    return out

def build_xor_grn() -> grn.grn:
    g = grn.grn()
    g.add_input_species("X1")
    g.add_input_species("X2")
    add_xor(g, "X1", "X2", out="Y", Kd=5.0, n=2.0)
    return g

def main():
    inputs   = [(0, 0), (0, 100), (100, 0), (100, 100)]
    expected = [0, 100, 100, 0]

    g = build_xor_grn()
    
    try:
        g.plot_network()
    except Exception as e:
        print("plot_network failed (ignoring):", e)

    simulate_sequence_and_check(g, inputs=inputs, expected=expected, out_names="Y")
    eq = g.generate_equations()
    print(eq)
if __name__ == "__main__":
    main()