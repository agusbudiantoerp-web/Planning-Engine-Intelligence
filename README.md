# Planning Engine Intelligence

A standalone Streamlit project-controls workspace built from the uploaded Planning AI engine. It is separate from Project Mining Control.

## Run

```bash
pip install -r requirements.txt
streamlit run app.py
```

## Deployment

On Streamlit Community Cloud, select this repository and set the app entrypoint to `app.py`.

## Scope and limitations

Includes CPM, DCMA checks (partial), EVM, S-Curve, BOQ/WBS mapping, contract RAG, XER utilities, lookahead, recovery suggestions, progress tracking, prompt library, and numeric verification. This is not Primavera P6 replacement and does not write back to P6. Validate all contractual outputs with a project-controls professional.
