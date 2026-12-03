# DuoPlay 

![DuoPlay](assets/duoplay-img.png)
DuoPlay media player for the browser, built with Streamlit by Emmanuel Duodu.

Features: playlist with search, drag and drop, folder loading, seek bar with time preview, volume up to 200%, speed control, shuffle and repeat (off, all, one), A-B loop, 3-band equalizer, three audio visualizations, subtitles (.srt/.vtt), video snapshots, sleep timer, fullscreen, keyboard shortcuts and a menu bar.

Files are opened in the browser and never uploaded to the server.

```bash
python -m pip install -r requirements.txt
python -m streamlit run streamlit_app.py
```

Deploy for free: push `streamlit_app.py`, `requirements.txt` and `.streamlit/config.toml` to GitHub, then create the app at share.streamlit.io with `streamlit_app.py` as the main file.
