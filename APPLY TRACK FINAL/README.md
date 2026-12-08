# ApplyTrack

A Streamlit app for tracking job and internship applications.

- See application counts, a colour-coded hiring pipeline, and upcoming deadlines.
- Search, sort, filter, edit, and remove applications. Save compensation, links, notes, and job descriptions.
- Compare resume keywords with a pasted or saved job description.
- Review monthly and status analytics, and move applications between trackers with CSV import and export.

## Run locally

From the ApplyTrack folder, run these commands in the VS Code terminal.

```powershell
python -m pip install -r requirements.txt
python -m streamlit run app.py
```

Open the Local URL shown in the terminal. Sample applications appear when your tracker is empty. Use the sidebar toggle to switch views.

Applications are saved in `applications.db` beside `app.py`. The first launch adds three optional fields to an existing database. Keep your database file when updating from the previous version.
