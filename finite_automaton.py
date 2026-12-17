def build_automaton(pattern: str, alphabet: list[str]) -> list[dict[str, int]]:
    m = len(pattern)
    transitions = []

    for state in range(m + 1):
        prefix_plus_char_base = pattern[:state]
        row = {}

        for char in alphabet:
            candidate = prefix_plus_char_base + char
            # Longest prefix of `pattern` that is also a suffix of `candidate`
            next_state = min(m, state + 1)
            while next_state > 0 and not candidate.endswith(pattern[:next_state]):
                next_state -= 1
            row[char] = next_state

        transitions.append(row)

    return transitions


def find_matches(text: str, pattern: str) -> list[int]:
    if not pattern:
        return []

    alphabet = sorted(set(pattern) | set(text))
    transitions = build_automaton(pattern, alphabet)

    m = len(pattern)
    state = 0
    matches = []

    for i, char in enumerate(text):
        state = transitions[state].get(char, 0)
        if state == m:
            matches.append(i - m + 1)

    return matches


if __name__ == "__main__":
    pattern = "ababaca"
    text = "abababbababaca"
    positions = find_matches(text, pattern)

    print("Pattern:", pattern)
    print("Text:", text)
    print("Matches at indices:", positions)
