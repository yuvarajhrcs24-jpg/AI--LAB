"""Practical 8: Forward chaining over first-order Horn clauses."""


def is_variable(value):
    return isinstance(value, str) and value.startswith("?")


def match(pattern, fact, substitution):
    if pattern[0] != fact[0] or len(pattern) != len(fact):
        return None
    result = substitution.copy()
    for p, f in zip(pattern[1:], fact[1:]):
        if is_variable(p):
            if p in result and result[p] != f:
                return None
            result[p] = f
        elif p != f:
            return None
    return result


def match_body(body, facts, substitution=None):
    if substitution is None:
        substitution = {}
    if not body:
        return [substitution]
    results = []
    first, rest = body[0], body[1:]
    for fact in facts:
        updated = match(first, fact, substitution)
        if updated is not None:
            results.extend(match_body(rest, facts, updated))
    return results


def substitute(atom, substitution):
    return tuple(atom[0] if index == 0 else substitution.get(value, value)
                 for index, value in enumerate(atom))


def forward_chain(facts, rules):
    known = set(facts)
    changed = True
    while changed:
        changed = False
        for body, head in rules:
            for substitution in match_body(body, known):
                conclusion = substitute(head, substitution)
                if conclusion not in known:
                    known.add(conclusion)
                    changed = True
    return known


def main():
    facts = {
        ("Parent", "Alice", "Bob"),
        ("Parent", "Bob", "Charlie"),
        ("Parent", "Charlie", "Diana")
    }
    rules = [
        ([("Parent", "?x", "?y"), ("Parent", "?y", "?z")],
         ("Grandparent", "?x", "?z")),
        ([("Parent", "?x", "?y")], ("Ancestor", "?x", "?y")),
        ([("Parent", "?x", "?y"), ("Ancestor", "?y", "?z")],
         ("Ancestor", "?x", "?z"))
    ]
    known = forward_chain(facts, rules)
    query = ("Grandparent", "Alice", "Charlie")
    print("Query:", query)
    print("Derived facts:")
    for fact in sorted(known):
        print(fact)
    print("Query proved:", "YES" if query in known else "NO")


if __name__ == "__main__":
    main()
