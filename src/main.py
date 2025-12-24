import os
from parser import parse_graph
from validator import validate_graph
from smv_generator import generate_smv
from runner import run_nusmv

# Dossier de base du projet
BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

# Fichiers d'entrée et de sortie
INPUT = os.path.join(BASE_DIR, "input", "Badge.json")
OUTPUT_DIR = os.path.join(BASE_DIR, "output")
OUTPUT = os.path.join(OUTPUT_DIR, "model3.smv")

def main():
    # --- Étape 1 : lire le graphe JSON ---
    data = parse_graph(INPUT)

    # --- Étape 2 : valider le graphe ---
    validate_graph(data)

    # --- Étape 3 : créer le dossier de sortie si nécessaire ---
    os.makedirs(OUTPUT_DIR, exist_ok=True)

    # --- Étape 4 : générer le fichier SMV ---
    generate_smv(data, OUTPUT)

    # --- Étape 5 : lancer NuSMV ---
    run_nusmv(OUTPUT)

if __name__ == "__main__":
    main()
