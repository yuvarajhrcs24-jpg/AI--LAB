"""Practical 7: Unification for simple first-order logic terms."""


def is_variable(term):
    return isinstance(term, str) and term.startswith("?")


def walk(term, substitution):
    while is_variable(term) and term in substitution:
        term = substitution[term]
    return term


def occurs(variable, term, substitution):
    term = walk(term, substitution)
    if variable == term:
        return True
    if isinstance(term, tuple):
        return any(occurs(variable, item, substitution) for item in term[1:])
    return False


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
    if isinstance(left, tuple) and isinstance(right, tuple) and len(left) == len(right) and left[0] == right[0]:
        for a, b in zip(left[1:], right[1:]):
            substitution = unify(a, b, substitution)
            if substitution is None:
                return None
        return substitution
    return None


def main():
    first = ("Knows", "John", "?x")
    second = ("Knows", "?y", "Mary")
    result = unify(first, second)
    print("First expression:", first)
    print("Second expression:", second)
    print("Most General Unifier:")
    if result is None:
        print("No unifier exists.")
    else:
        for variable in sorted(result):
            print(f"{variable} = {walk(result[variable], result)}")


if __name__ == "__main__":
    main()
