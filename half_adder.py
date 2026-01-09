import grn
from test_helpers import ensure_input, ensure_species, simulate_sequence_and_check
from xor import add_xor

def add_half_adder(
    g,
    A: str,
    B: str,
    sum_out: str = "S",
    carry_out: str = "C",
    alpha: float = 10.0,
    Kd: float = 5.0,
    n: float = 2.0,
    init_sum: float = 0.1,
    init_carry: float = 0.1,
) -> tuple[str, str]:
    ensure_input(g, A)
    ensure_input(g, B)

    ensure_species(g, sum_out, init_sum, prefix="HA")
    add_xor(g, A, B, out=sum_out, alpha=alpha, Kd=Kd, n=n, out_init=init_sum)

    ensure_species(g, carry_out, init_carry)
    g.add_gene(
        alpha,
        [
            {"name": A, "type": 1, "Kd": Kd, "n": n},
            {"name": B, "type": 1, "Kd": Kd, "n": n},
        ],
        [{"name": carry_out}],
        "and",
    )

    return sum_out, carry_out

def build_half_adder_grn() -> grn.grn:
    g = grn.grn()
    g.add_input_species("A")
    g.add_input_species("B")
    add_half_adder(g, "A", "B", sum_out="S", carry_out="C")
    return g

def main():
    g = build_half_adder_grn()
    try:
        g.plot_network()
    except Exception as e:
        print("plot_network failed (can ignore):", e)

    inputs   = [(0,0), (0,100), (100,0), (100,100)]
    expected = [(0,0), (100,0), (100,0), (0,100)]

    simulate_sequence_and_check(g, inputs=inputs, expected=expected, out_names=("S","C"))
    eq = g.generate_equations()
    print(eq)
if __name__ == "__main__":
    main()
