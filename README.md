# Molecular biology app

Coursework Streamlit app for exploring single-cell RNA-seq data. Built for the Software Technology course at Ionian University, Department of Informatics, academic year 2024-2025. The interface is in Greek. A Greek README is in [README_GR.md](README_GR.md).

This is an educational prototype. It is not a clinical or diagnostic tool.

## What the app includes

`app.py` opens these pages:

- Data preprocessing: quality control, filtering, and normalization (`modules/data_preprocessing.py`)
- Data integration: Scanorama batch correction when Scanorama imports (`modules/data_integration.py` calls `scanorama.integrate`)
- Differential expression (`modules/deg_analysis.py`)
- Plots (`modules/visualization.py`)
- Cell annotation (`modules/cell_annotation.py`)
- A project-info page

Decoupler-based annotation and the ML annotation path are placeholders. Both fall back to the score-based annotation method in `perform_decoupler_annotation` and `perform_ml_annotation`.

The tree also contains `*_complete.py` and `*_old.py` copies. `app.py` loads the complete integration, differential-expression, visualization, and annotation modules.

Docker files are included (`Dockerfile`, `docker-compose.yml`). A sample table is in `data/sample_data.csv`. Plot images in the repository were exported from this project. Large `.h5ad` files are not in the public repo.

## Run

Python 3.10+ is a practical target. Scanpy and Scanorama stacks are heavy.

```bash
python -m venv venv
venv\Scripts\activate
pip install -r requirements.txt
streamlit run app.py
```

Open http://localhost:8501.

`run_large_files.py` is a separate startup script for bigger files. It is in the repo; this README does not claim a measured memory limit.

Docker:

```bash
docker build -t molecular-biology-app .
docker run -p 8501:8501 molecular-biology-app
```

## Stack

From `requirements.txt`: Streamlit, pandas, NumPy, scikit-learn, SciPy, Scanpy, Scanorama, AnnData, Plotly, Matplotlib, Seaborn, UMAP, leidenalg. Decoupler is listed as a dependency. The annotation page does not complete a Decoupler run; it falls back as described above.

## License

Educational coursework. All rights reserved by the author unless a later license says otherwise.
