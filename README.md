# GenAI Project

This repository contains notebooks and Python scripts for Vector DB and RAG experiments.

## Prerequisites
- Python 3.10+
- VS Code
- Git

## Recommended setup in VS Code
1. Open the repository folder in VS Code.
2. Create and activate a virtual environment:
   - Windows PowerShell:
     ```powershell
     py -m venv .venv
     .\.venv\Scripts\Activate.ps1
     ```
3. Install the required packages:
   ```powershell
   pip install jupyter notebook ipykernel chromadb llama-index openai
   ```
4. Register the environment with Jupyter:
   ```powershell
   python -m ipykernel install --user --name genai-env --display-name "Python (genai-env)"
   ```

## Running notebooks
- Open any `.ipynb` file in VS Code.
- Select the kernel named `Python (genai-env)`.
- Run cells from the notebook interface.

## Running Python scripts
From the terminal:
```powershell
python lang1.py
```

## Notes
- Keep your API keys in a local `.env` file.
- Do not commit secrets to GitHub.
