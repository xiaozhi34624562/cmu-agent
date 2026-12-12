"""A CPU-only accounting exercise. Run with Python 3.9 or newer."""
import json
from math import exp, isclose


def cost(kv_heads, *, layers=32, query_heads=32, dim=128, history=32768,
         shared_layers=1, window=None, selected=None, element_bytes=2):
    """Report logical storage, per-layer streamed payload and QK + AV work.

    Count old tokens for one sequence. Each KV group reads the same set of
    positions once per consuming layer. No selector, writes or hardware effects.
    """
    sizes = [kv_heads, layers, query_heads, dim, history, shared_layers, element_bytes]
    if any(size <= 0 for size in sizes) or layers % shared_layers or query_heads % kv_heads:
        raise ValueError("Use positive sizes and equal groups")
    if any(size is not None and size <= 0 for size in [window, selected]):
        raise ValueError("A window or selection budget must be positive")
    stored = history if window is None else min(window, history)
    visited = stored if selected is None else min(stored, selected)
    pair_bytes = 2 * kv_heads * dim * element_bytes
    return {
        "resident_bytes": (layers // shared_layers) * stored * pair_bytes,
        "read_bytes_per_step": layers * visited * pair_bytes,
        "attention_flops_per_step": 4 * layers * query_heads * visited * dim,
    }


def ring(window, length):
    """Return the last positions in chronological order, including after wrap."""
    slots = [None] * window
    for i in range(length):
        slots[i % window] = i
    return [slots[i % window] for i in range(max(0, length - window), length)]


def weighted_value(entries):
    """Each entry is (logit, scalar value). Subtract max for stable softmax."""
    peak = max(score for score, _ in entries)
    weights = [exp(score - peak) for score, _ in entries]
    return sum(w * value for w, (_, value) in zip(weights, entries)) / sum(weights)


def main():
    rows = {
        "MHA": cost(32),
        "GQA8": cost(8),
        "GQA8_CLA2": cost(8, shared_layers=2),
        "GQA8_window4096": cost(8, window=4096),
        "GQA8_select2048": cost(8, selected=2048),
    }
    base = rows["GQA8"]
    assert base["resident_bytes"] == 4 * 2**30
    assert rows["MHA"]["attention_flops_per_step"] == base["attention_flops_per_step"]
    assert rows["GQA8_CLA2"]["resident_bytes"] * 2 == base["resident_bytes"]
    assert rows["GQA8_CLA2"]["read_bytes_per_step"] == base["read_bytes_per_step"]
    assert rows["GQA8_select2048"]["resident_bytes"] == base["resident_bytes"]
    assert rows["GQA8_select2048"]["read_bytes_per_step"] * 16 == base["read_bytes_per_step"]
    assert rows["GQA8_window4096"]["resident_bytes"] * 8 == base["resident_bytes"]
    for length in (1, 4, 6, 13):
        assert ring(4, length) == list(range(max(0, length - 4), length))
    assert cost(8, history=7, window=4096) == cost(8, history=7)
    # One history block with two tokens and a causal current block with one.
    first, second = [(0, 0), (0, 0)], [(0, 9)]
    joint = weighted_value(first + second)
    separate = (weighted_value(first) + weighted_value(second)) / 2
    assert isclose(joint, 3) and isclose(separate, 4.5)
    print(json.dumps({"costs": rows, "ring": ring(4, 6),
                      "joint_softmax": joint, "mean_of_blocks": separate}, indent=2))


if __name__ == "__main__":
    main()
