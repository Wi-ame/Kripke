import subprocess
import os

# Chemin complet vers NuSMV.exe
NUSMV_PATH = r"C:\Users\lenovo\Downloads\NuSMV-2.7.1-win64\NuSMV-2.7.1-win64\bin\NuSMV.exe"

def run_nusmv(smv_file):
    print("\n▶ Lancement de NuSMV...\n")

    log_file = os.path.join(os.path.dirname(smv_file), "nusmv_output.txt")

    # Lancer NuSMV et rediriger la sortie vers le fichier
    with open(log_file, "w", encoding="cp1252") as f:  # encodage Windows
        subprocess.run(
            [NUSMV_PATH, smv_file],
            stdout=f,
            stderr=f,
            shell=True
        )

    print("✔ Vérification terminée")
    print(f"✔ Résultats enregistrés dans : {log_file}\n")

    # Lire le fichier en spécifiant l'encodage Windows
    with open(log_file, "r", encoding="cp1252") as f:
        print(f.read())
