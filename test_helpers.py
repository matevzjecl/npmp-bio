import simulator
import numpy as np
import matplotlib.pyplot as plt

def ensure_input(g, name: str) -> str:
    """Ensure input species exists. Returns the name."""
    # 1. If it's already an internal wire (dynamic species), do nothing.
    if hasattr(g, "species_names") and name in g.species_names:
        return name

    # 2. If it's already an input, do nothing.
    if hasattr(g, "input_species_names") and name in g.input_species_names:
        return name

    # 3. Otherwise, register it.
    try:
        g.add_input_species(name)
    except Exception:
        pass
    return name

def ensure_species(g, name: str, init: float = 0.1, prefix: str = "") -> str:
    """
    Ensure internal species exists with an optional prefix.
    Returns the final unique name used.
    """
    full_name = f"{prefix}{name}"
    
    try:
        if hasattr(g, "species_names") and full_name in g.species_names:
            return full_name
    except Exception:
        pass
    
    try:
        g.add_species(full_name, init)
    except Exception:
        pass
        
    return full_name

def simulate_sequence_and_check(
    g,
    *,
    inputs,
    expected,
    out_names,
    t_single: int = 250,
    thr: float = 50,
    plot_on: bool = True,
):
    if isinstance(out_names, str):
        out_names = (out_names,)

    T, Y = simulator.simulate_sequence(g, inputs, t_single=t_single, plot_on=plot_on)
    out_idxs = []
    for name in out_names:
        if name not in g.species_names:
            raise RuntimeError(f"'{name}' not in species_names: {g.species_names}")
        out_idxs.append(g.species_names.index(name))

    pred = []
    print("\n=== Segment check ===")
    for k, IN in enumerate(inputs):
        t0, t1 = k * t_single, (k + 1) * t_single
        mask = (T >= t0) & (T < t1)

        seg_pred = []
        for idx in out_idxs:
            y_seg = Y[mask, idx]
            tail = y_seg[int(0.9 * len(y_seg)) :]
            y_bin = 100 if float(np.mean(tail)) > thr else 0
            seg_pred.append(y_bin)

        seg_pred = tuple(seg_pred)
        if len(seg_pred) == 1:
            seg_pred = seg_pred[0]

        pred.append(seg_pred)
        ok = (pred[-1] == expected[k])
        print(f"IN={IN} -> pred={pred[-1]} expected={expected[k]} {'OK' if ok else 'FAIL'}")

    print("\npred:", pred)
    print("expected:", expected)
    print("match:", pred == expected)

    if plot_on:
        plt.show(block=True)

    return T, Y, pred