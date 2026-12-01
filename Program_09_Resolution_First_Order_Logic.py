"""Practical 9: First-order resolution proof by refutation."""


def is_variable(term):
    return isinstance(term, str) and term.startswith("?")


def walk(term, substitution):
    while is_variable(term) and term in substitution:
        term = substitution[term]
    return term


def occurs(variable, term, substitution):
    term = walk(term, substitution)
    return variable == term


def unify(left, right, substitution=None):
    if substitution is None:
        substitution = {}
    left = walk(left, substitution)
    right = walk(right, substitution)
    if left == right:
        return substitution
    if is_variable(left):
        if occurs(left, right, substitution):
            return None
        substitution[left] = right
        return substitution
    if is_variable(right):
        if occurs(right, left, substitution):
            return None
        substitution[right] = left
        return substitution
    return None


def apply_substitution(literal, substitution):
    sign, predicate, arguments = literal
    return sign, predicate, tuple(walk(arg, substitution) for arg in arguments)


def resolve(first, second):
    resolvents = set()
    for lit1 in first:
        for lit2 in second:
            sign1, pred1, args1 = lit1
            sign2, pred2, args2 = lit2
            if sign1 == sign2 or pred1 != pred2 or len(args1) != len(args2):
                continue
            substitution = {}
            valid = True
            for a, b in zip(args1, args2):
                substitution = unify(a, b, substitution)
                if substitution is None:
                    valid = False
                    break
            if not valid:
                continue
            remaining = {apply_substitution(lit, substitution)
                         for lit in (first - {lit1}) | (second - {lit2})}
            resolvents.add(frozenset(remaining))
    return resolvents


def display_clause(clause):
    if not clause:
        return "{}"
    parts = []
    for positive, predicate, args in sorted(clause, key=repr):
        atom = f"{predicate}({', '.join(args)})"
        parts.append(atom if positive else "~" + atom)
    return " OR ".join(parts)


def resolution(clauses):
    known = list(clauses)
    seen = set(known)
    index = 0
    while index < len(known):
        first = known[index]
        for other_index in range(index):
            second = known[other_index]
            for resolvent in resolve(first, second):
                if not resolvent:
                    return True
                if resolvent not in seen:
                    seen.add(resolvent)
                    known.append(resolvent)
        index += 1
    return False


def main():
    # KB: Man(Socrates), and for every x, Man(x) -> Mortal(x).
    # Negated query: ~Mortal(Socrates).
    clauses = [
        frozenset({(True, "Man", ("Socrates",))}),
        frozenset({(False, "Man", ("?x",)), (True, "Mortal", ("?x",))}),
        frozenset({(False, "Mortal", ("Socrates",))})
    ]
    print("Initial clauses:")
    for clause in clauses:
        print(display_clause(clause))
    proved = resolution(clauses)
    print("Empty clause derived:", "YES" if proved else "NO")
    print("Result:", "KB entails Mortal(Socrates)" if proved else "Query not proved")


if __name__ == "__main__":
    main()
