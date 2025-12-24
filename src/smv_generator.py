def generate_smv(data, output_file):
    states = data["states"]
    initial = data["initial_state"]
    transitions = data["transitions"]
    labels = data["labels"]
    properties = data["ctl_properties"]

    with open(output_file, "w", encoding="utf-8") as f:
        f.write("MODULE main\n")
        f.write("VAR\n")
        f.write(f"  state : {{{', '.join(states)}}};\n\n")

        f.write("ASSIGN\n")
        f.write(f"  init(state) := {initial};\n")
        f.write("  next(state) := case\n")

        for s in transitions:
            targets = transitions[s]
            if len(targets) == 1:
                f.write(f"    state = {s} : {targets[0]};\n")
            else:
                f.write(f"    state = {s} : {{{', '.join(targets)}}};\n")

        f.write("  esac;\n\n")

        f.write("DEFINE\n")
        used_props = set(p for ps in labels.values() for p in ps)

        for p in used_props:
            conds = [f"state = {s}" for s in states if p in labels.get(s, [])]
            f.write(f"  {p} := {' | '.join(conds)};\n")

        f.write("\n")
        for prop in properties:
            f.write(f"SPEC {prop}\n")

    print(f"✔ Fichier SMV généré : {output_file}")
