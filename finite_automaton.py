def compute_transition_function(pattern: str, alphabet: list[str]) -> dict[int, dict[str, int]]:
    m = len(pattern)
    delta: dict[int, dict[str, int]] = {}

    for q in range(m + 1):
        delta[q] = {}
        p_q = pattern[:q]

        for a in alphabet:
            k = min(m + 1, q + 2)
            p_qa = p_q + a

            while True:
                k -= 1
                if k == 0 or p_qa.endswith(pattern[:k]):
                    break

            delta[q][a] = k

    return delta


def finite_automaton_matcher(text: str, delta: dict[int, dict[str, int]], m: int) -> list[int]:
    matches: list[int] = []
    q = 0

    for i in range(len(text)):
        ch = text[i]
        if ch in delta[q]:
            q = delta[q][ch]
        else:
            q = 0

        if q == m:
            matches.append(i - m + 1)

    return matches


if __name__ == "__main__":
    pattern = "ababaca"
    text = "abababbababaca"
    alphabet = sorted(set(pattern) | set(text))

    delta = compute_transition_function(pattern, alphabet)
    positions = finite_automaton_matcher(text, delta, len(pattern))

    print("Pattern:", pattern)
    print("Text:", text)
    print("Matches at indices:", positions)

    print("\nTransition table (state q -> {char: next_state}):")
    for state in range(len(pattern) + 1):
        print(f"  q={state}: {delta[state]}")
