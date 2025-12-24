def validate_graph(data):
    states = data["states"]
    initial = data["initial_state"]
    transitions = data["transitions"]
    labels = data["labels"]

    if initial not in states:
        raise ValueError("État initial invalide")

    for s in states:
        if s not in transitions:
            raise ValueError(f"L'état {s} n'a pas de transitions")
        if len(transitions[s]) == 0:
            raise ValueError(f"L'état {s} doit avoir au moins une transition sortante")
        for t in transitions[s]:
            if t not in states:
                raise ValueError(f"Transition invalide : {s} -> {t}")

    for s in labels:
        if s not in states:
            raise ValueError(f"Label sur état inexistant : {s}")

    print("✔ Graphe valide (structure de Kripke)")
