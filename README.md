# Ramjet Unified Dashboard (Streamlit)

Keep `app.py`, `dashboard.html` and `requirements.txt` in the same folder.

## Run on your computer
    pip install -r requirements.txt
    streamlit run app.py

It opens at http://localhost:8501

## Put it online (Streamlit Community Cloud, free)
1. Create a GitHub repository and upload the files.
2. Go to https://share.streamlit.io and sign in with GitHub.
3. Choose **Create app**, pick your repository and branch, set the main file to `app.py`, and deploy.

## Making changes
The layout and calculations are in `dashboard.html`. `app.py` only displays it.
