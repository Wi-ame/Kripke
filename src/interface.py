import tkinter as tk
from tkinter import filedialog, messagebox, scrolledtext
from parser import parse_graph
from validator import validate_graph
from smv_generator import generate_smv
from runner import run_nusmv
import os
import subprocess

class KripkeGUI:
    def __init__(self, root):
        self.root = root
        self.root.title("Kripke Model Checker")
        self.root.geometry("950x700")
        self.root.configure(bg="#f0f0f0")

        # Titre
        title = tk.Label(root, text="Kripke Model Checker", font=("Arial", 18, "bold"), bg="#f0f0f0", fg="#333")
        title.pack(pady=10)

        # Bouton pour charger JSON
        self.load_btn = tk.Button(
            root, text="📂 Charger Graphe JSON", command=self.load_json,
            bg="#4CAF50", fg="white", font=("Arial", 12, "bold"), width=25
        )
        self.load_btn.pack(pady=10)

        # Zone texte pour afficher les résultats
        self.output_area = scrolledtext.ScrolledText(
            root, width=120, height=35, font=("Consolas", 10), bg="#1e1e1e", fg="#dcdcdc", insertbackground="white"
        )
        self.output_area.pack(pady=5, padx=10)

        # Bouton pour lancer NuSMV
        self.run_btn = tk.Button(
            root, text="▶ Lancer NuSMV", command=self.run_nusmv_model,
            state=tk.DISABLED, bg="#2196F3", fg="white", font=("Arial", 12, "bold"), width=25
        )
        self.run_btn.pack(pady=10)

        # Fichiers
        self.input_file = ""
        self.output_file = ""

        # Définir les couleurs
        self.output_area.tag_config("true", foreground="#00FF00")
        self.output_area.tag_config("false", foreground="#FF5555")
        self.output_area.tag_config("counterexample", foreground="#FFA500")
        self.output_area.tag_config("info", foreground="#00BFFF")
        self.output_area.tag_config("error", foreground="#FF0000", font=("Consolas", 10, "bold"))

    def load_json(self):
        self.input_file = filedialog.askopenfilename(filetypes=[("JSON Files", "*.json")])
        if self.input_file:
            # Générer un .smv dans le même dossier
            self.output_file = os.path.join(os.path.dirname(self.input_file), "model.smv")
            self.output_area.insert(tk.END, f"📂 Fichier chargé : {self.input_file}\n", "info")
            self.run_btn.config(state=tk.NORMAL)

    def run_nusmv_model(self):
        if not self.input_file:
            messagebox.showwarning("Avertissement", "Veuillez d'abord charger un graphe JSON.")
            return

        try:
            # --- Étape 1 : parse et valider le graphe ---
            data = parse_graph(self.input_file)
            validate_graph(data)
            generate_smv(data, self.output_file)
            self.output_area.insert(tk.END, f"✅ Fichier SMV généré : {self.output_file}\n", "info")

            # --- Étape 2 : exécuter NuSMV ---
            nusmv_path = r"C:\Users\lenovo\Downloads\NuSMV-2.7.1-win64\NuSMV-2.7.1-win64\bin\NuSMV.exe"
            result = subprocess.run([nusmv_path, self.output_file], capture_output=True, text=True, shell=True)
            output = result.stdout + "\n" + result.stderr

            # --- Étape 3 : colorer la sortie ---
            for line in output.splitlines():
                line = line.strip()
                if "-- specification" in line and "is true" in line:
                    self.output_area.insert(tk.END, line + "\n", "true")
                elif "-- specification" in line and "is false" in line:
                    self.output_area.insert(tk.END, line + "\n", "false")
                elif "Trace Description:" in line or "Trace Type:" in line:
                    self.output_area.insert(tk.END, line + "\n", "counterexample")
                elif "***" in line or "Error" in line:
                    self.output_area.insert(tk.END, line + "\n", "error")
                else:
                    self.output_area.insert(tk.END, line + "\n")

            self.output_area.insert(tk.END, "\n", "info")
            self.output_area.see(tk.END)

        except Exception as e:
            messagebox.showerror("Erreur", str(e))

if __name__ == "__main__":
    root = tk.Tk()
    app = KripkeGUI(root)
    root.mainloop()
