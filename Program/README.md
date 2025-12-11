## Getting Started

Welcome to the VS Code Java world. Here is a guideline to help you get started to write Java code in Visual Studio Code.

Project: UAS PMKA v1 - NLP Q&A for Rekayasa Instrumentasi dan Automasi

Contents added:
- `create_dataset.py` : script that fetches https://ia.itera.ac.id/ to extract facts and generates `dataset_qna.csv` with 400 Q&A pairs.
- `dataset_qna.csv` : generated dataset (run `create_dataset.py` to produce it in your environment).
- `qa_model.py` : TF-IDF + Cosine similarity Q&A model with Indonesian preprocessing (Sastrawi stemmer).
- `app.py` : Streamlit GUI for interactive Q&A.
- `requirements.txt` : Python dependencies.
- `sample_queries.txt` : 20 sample test queries.

Additional features added:
- Each Q&A entry now includes `deskripsi` (short explanation) and `link` (sumber/prodi) so the app displays a clearer description and a clickable source link per jawaban.
`qa_model.py` now supports optional supervised training using an `SGDClassifier` trained with multiple `epochs` using `partial_fit`. You can train the classifier via Python (CLI) using the `train_classifier` method.

Quick start
1. Create and activate a Python virtual environment.
	PowerShell example:

```powershell
python -m venv .venv; .\.venv\Scripts\Activate.ps1
pip install -r requirements.txt
```

2. Generate/update the dataset (this will produce `dataset_qna.csv` with `deskripsi` and `link` columns):

```powershell
python create_dataset.py
```

3. (Optional) Train the supervised classifier using epochs (local):

You can either call the `train_classifier` method from Python, or use the
convenience CLI script `train.py` which prints epoch progress and saves the
trained classifier to `qa_classifier.joblib`.

```powershell
# Using train.py (recommended):
& ".\.venv\Scripts\python.exe" train.py --epochs 10

# Or call the method directly (quick):
& ".\.venv\Scripts\python.exe" -c "from qa_model import QAModel; m=QAModel('dataset_qna.csv'); m.train_classifier(epochs=5); print('Trained')"
```

4. Run the Streamlit GUI:

```powershell
streamlit run app.py
```

Notes
 - The generator attempts to fetch public facts from `https://ia.itera.ac.id/` then creates 400 Q&A pairs by templating and paraphrasing. Each pair now includes a short explanation and a source link.
 - The model uses TF-IDF and a simple Indonesian preprocessing flow (lowercase, stopword removal). Optionally the `SGDClassifier` can be trained using epochs to improve matching for more natural queries.

## Folder Structure

The workspace contains two folders by default, where:


Meanwhile, the compiled output files will be generated in the `bin` folder by default.

> If you want to customize the folder structure, open `.vscode/settings.json` and update the related settings there.

## Dependency Management

The `JAVA PROJECTS` view allows you to manage your dependencies. More details can be found [here](https://github.com/microsoft/vscode-java-dependency#manage-dependencies).
