import os
import nbformat
from nbclient import NotebookClient

def execute_notebook(nb_path):
    print(f"Reading {nb_path}...")
    with open(nb_path, "r", encoding="utf-8") as f:
        nb = nbformat.read(f, as_version=4)

    print("Executing notebook cells...")
    client = NotebookClient(nb, timeout=600, kernel_name="python3")
    client.execute()

    print(f"Writing outputs back to {nb_path}...")
    with open(nb_path, "w", encoding="utf-8") as f:
        nbformat.write(nb, f)
    print("Notebook executed and saved successfully!")

if __name__ == "__main__":
    execute_notebook("knn.ipynb")
