"""Practical 6: Check propositional-logic entailment using a truth table."""

from itertools import product


def knowledge_base(model):
    # P -> Q, Q -> R, and P
    return ((not model["P"] or model["Q"])
            and (not model["Q"] or model["R"])
            and model["P"])


def entails(symbols, kb, query):
    counterexamples = []
    for values in product((False, True), repeat=len(symbols)):
        model = dict(zip(symbols, values))
        if kb(model) and not query(model):
            counterexamples.append(model)
    return len(counterexamples) == 0, counterexamples


def main():
    symbols = ["P", "Q", "R"]
    query = lambda model: model["R"]
    result, counterexamples = entails(symbols, knowledge_base, query)
    print("Knowledge Base: (P -> Q) AND (Q -> R) AND P")
    print("Query: R")
    print("KB entails query:", "YES" if result else "NO")
    print("Counterexamples:", len(counterexamples))


if __name__ == "__main__":
    main()
