import grn
from half_adder import add_half_adder
from test_helpers import ensure_input, ensure_species, simulate_sequence_and_check

def add_full_adder(
    g,
    A: str,
    B: str,
    Cin: str,
    sum_out: str = "Sum",
    cout_out: str = "Cout",
    alpha: float = 10.0,
    Kd: float = 5.0,
    n: float = 2.0,
    init_sum: float = 0.1,
    init_cout: float = 0.1,
) -> tuple[str, str]:
    ensure_input(g, A)
    ensure_input(g, B)
    ensure_input(g, Cin)

    ensure_species(g, sum_out, init_sum)
    ensure_species(g, cout_out, init_cout)

    sum_out1 = ensure_species(g, "S1", init_sum,  prefix="FA_")
    cout_out1 = ensure_species(g, "C1", init_cout, prefix="FA_")
    cout_out2 = ensure_species(g, "C2", init_cout, prefix="FA_")

    add_half_adder(g, A, B, sum_out=sum_out1, carry_out=cout_out1, alpha=alpha, Kd=Kd, n=n)
    add_half_adder(g, sum_out1, Cin, sum_out=sum_out, carry_out=cout_out2, alpha=alpha, Kd=Kd, n=n)

    g.add_gene(
        alpha,
        [
            {"name": cout_out1, "type": 1, "Kd": Kd, "n": n},
            {"name": cout_out2, "type": 1, "Kd": Kd, "n": n},
        ],
        [{"name": cout_out}],
        "or",
    )

    return sum_out, cout_out

def build_full_adder_grn() -> grn.grn:
    g = grn.grn()
    g.add_input_species("A")
    g.add_input_species("B")
    g.add_input_species("Cin")
    add_full_adder(g, "A", "B", "Cin", sum_out="Sum", cout_out="Cout")
    return g

def main():
    g = build_full_adder_grn()
    try:
        g.plot_network()
    except Exception as e:
        print("plot_network failed (can ignore):", e)

    inputs = [
        (0,0,0),
        (0,0,100),
        (0,100,0),
        (0,100,100),
        (100,0,0),
        (100,0,100),
        (100,100,0),
        (100,100,100),
    ]
    expected = [
        (0,0),
        (100,0),
        (100,0),
        (0,100),
        (100,0),
        (0,100),
        (0,100),
        (100,100),
    ]

    simulate_sequence_and_check(g, inputs=inputs, expected=expected, out_names=("Sum","Cout"), t_single=500)
    eq = g.generate_equations()
    print(eq)

if __name__ == "__main__":
    main()
