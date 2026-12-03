# DuoPlay 

**A desktop-style media player that runs in your browser, built with Python and Streamlit.**

![DuoPlay](assets/duoplay-img.png)

**Live demo:** [emduoplay.streamlit.app](https://emduoplay.streamlit.app)

DuoPlay plays your audio and video files with a familiar desktop-player layout: a menu bar, a playlist, a seek bar and an equalizer. Your files are opened in the browser and are never uploaded to a server.

## Features

**Playback**
- Play, pause, stop, previous and next
- Shuffle and repeat (off, all, one)
- Speed from 0.5x to 2x
- A-B loop for repeating a section
- Sleep timer

**Audio**
- Volume up to 200%
- 3-band equalizer with Flat, Bass boost, Vocal and Treble presets
- Live visualizations: spectrum bars, circular spectrum and waveform

**Video**
- Fullscreen
- Subtitles (.srt and .vtt)
- Snapshots saved as PNG

**Playlist**
- Drag and drop files or load a whole folder
- Search, durations and remove items
- Automatic play of the next item

**Controls**
- Menu bar and keyboard shortcuts
- Browser media keys

## Run it locally

```bash
git clone [https://github.com/emmanuelyawduodu/YOUR-REPO-NAME.git](https://github.com/emmanuelyawduodu/YOUR-REPO-NAME.git)
cd YOUR-REPO-NAME
python -m pip install -r requirements.txt
python -m streamlit run streamlit_app.py
```

## Deploy for free

1. Push `streamlit_app.py`, `requirements.txt` and `.streamlit/config.toml` to GitHub.
2. Go to [share.streamlit.io](https://share.streamlit.io) and create a new app.
3. Choose your repository and set `streamlit_app.py` as the main file.

## Supported formats

mp3, wav, ogg, flac, m4a, mp4, webm and mov. mkv, avi and wmv depend on your browser.

## Keyboard shortcuts

| Key | Action |
|---|---|
| Space | Play / pause |
| Left / Right | Seek 5 s (Shift for 30 s) |
| Up / Down | Volume |
| N / P | Next / previous |
| M | Mute |
| F | Fullscreen |
| S | Snapshot |
| [ / ] | Slower / faster |
| B | A-B loop |
| E | Equalizer |
| V | Change visualization |

## How it works

The player is a single HTML, CSS and JavaScript interface embedded in Streamlit. Files are played through the browser's media element. The Web Audio API provides the volume gain, the equalizer and the visualizer.

## Privacy

Files stay on your device and are never sent to a server.

## Author

Built by **Emmanuel Duodu**.
- GitHub: [@emmanuelyawduodu](https://github.com/emmanuelyawduodu)
- Live app: [emduoplay.streamlit.app](https://emduoplay.streamlit.app)
