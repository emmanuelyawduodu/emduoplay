"""DuoPlay  - Emmanuel Duodu
Browser version of the DuoPlay media player, built with Streamlit.
Visitors upload their own audio/video files; playback happens in their browser.
"""
import random

import streamlit as st
import streamlit.components.v1 as components

st.set_page_config(page_title="DuoPlay | Emmanuel Duodu", page_icon="🎵", layout="wide")

AUDIO_EXT = ("mp3", "wav", "ogg", "flac", "m4a", "aac")
VIDEO_EXT = ("mp4", "webm", "mov", "m4v", "ogv")
MIME = {"mp3": "audio/mpeg", "wav": "audio/wav", "ogg": "audio/ogg", "flac": "audio/flac",
        "m4a": "audio/mp4", "aac": "audio/aac", "mp4": "video/mp4", "webm": "video/webm",
        "mov": "video/quicktime", "m4v": "video/mp4", "ogv": "video/ogg"}

st.markdown(
    """
    <style>
      .block-container{padding-top:1.4rem;max-width:1100px}
      h1{letter-spacing:-.02em}
      .duo-tag{color:#ff8a3d;font-family:monospace;font-size:.85rem}
    </style>
    """,
    unsafe_allow_html=True,
)

BANNER = """
<canvas id="c" style="width:100%;height:110px;display:block;border-radius:12px;background:#161616"></canvas>
<script>
const c=document.getElementById('c'),x=c.getContext('2d');
function size(){const d=devicePixelRatio||1;c.width=c.clientWidth*d;c.height=110*d;x.setTransform(d,0,0,d,0,0)}
size();addEventListener('resize',size);
const W=()=>c.clientWidth,H=110,N=[];
for(let i=0;i<46;i++)N.push({x:Math.random()*W(),y:Math.random()*H,vx:(Math.random()-.5)*.5,vy:(Math.random()-.5)*.5,f:Math.random()*6});
let t=0;
function draw(){t+=.03;x.clearRect(0,0,W(),H);
 N.forEach(n=>{n.x+=n.vx;n.y+=n.vy;if(n.x<0||n.x>W())n.vx*=-1;if(n.y<0||n.y>H)n.vy*=-1});
 for(let i=0;i<N.length;i++)for(let j=i+1;j<N.length;j++){const dx=N[i].x-N[j].x,dy=N[i].y-N[j].y,d=Math.hypot(dx,dy);
  if(d<90){x.strokeStyle='rgba(255,138,61,'+(1-d/90)*.5+')';x.beginPath();x.moveTo(N[i].x,N[i].y);x.lineTo(N[j].x,N[j].y);x.stroke()}}
 N.forEach(n=>{x.fillStyle='rgba(255,138,61,'+(.4+.5*Math.sin(t*2+n.f)**2)+')';x.beginPath();x.arc(n.x,n.y,2,0,6.2832);x.fill()});
 x.font='800 34px Inter,Arial,sans-serif';x.textAlign='center';x.textBaseline='middle';x.fillStyle='rgba(242,242,242,.92)';
 x.fillText('DuoPlay  ·  Emmanuel Duodu',W()/2,H/2);
 x.font='600 11px monospace';x.fillStyle='rgba(255,138,61,.9)';x.textAlign='left';x.fillText('DuoNet',12,H-14);
 requestAnimationFrame(draw)}
draw();
</script>
"""
components.html(BANNER, height=120)

st.title("DuoPlay Web")
st.caption("Audio and video player by Emmanuel Duodu. Your files stay in your browser session and are not saved.")

# ------------------------------------------------------------------ state
ss = st.session_state
ss.setdefault("index", 0)
ss.setdefault("order", [])
ss.setdefault("shuffle", False)
ss.setdefault("loop", False)

with st.sidebar:
    st.header("Playlist")
    files = st.file_uploader(
        "Add audio or video",
        type=list(AUDIO_EXT + VIDEO_EXT),
        accept_multiple_files=True,
        help="Files are held in memory for this session only.",
    )
    ss.shuffle = st.toggle("Shuffle", value=ss.shuffle)
    ss.loop = st.toggle("Loop current item", value=ss.loop)
    autoplay = st.toggle("Autoplay", value=False, help="Browsers may block autoplay until you click once.")
    query = st.text_input("Search playlist")

if not files:
    st.info("Add audio or video files from the sidebar to begin. Supported: "
            + ", ".join(AUDIO_EXT + VIDEO_EXT) + ".")
    st.stop()

names = [f.name for f in files]
visible = [i for i, n in enumerate(names) if query.lower() in n.lower()] or list(range(len(names)))
ss.index = min(ss.index, len(files) - 1)
if ss.index not in visible:
    ss.index = visible[0]


def step(delta):
    pos = visible.index(ss.index)
    if ss.shuffle and len(visible) > 1:
        ss.index = random.choice([i for i in visible if i != ss.index])
    else:
        ss.index = visible[(pos + delta) % len(visible)]


col_prev, col_pick, col_next = st.columns([1, 6, 1])
col_prev.button("⏮ Prev", on_click=step, args=(-1,), use_container_width=True)
col_next.button("Next ⏭", on_click=step, args=(1,), use_container_width=True)
choice = col_pick.selectbox(
    "Now playing", visible, index=visible.index(ss.index),
    format_func=lambda i: ("🎬 " if names[i].lower().endswith(VIDEO_EXT) else "♫ ") + names[i],
    label_visibility="collapsed",
)
ss.index = choice

current = files[ss.index]
ext = current.name.rsplit(".", 1)[-1].lower()
data = current.getvalue()
st.subheader(current.name.rsplit(".", 1)[0])
st.markdown(f"<span class='duo-tag'>Item {visible.index(ss.index) + 1} of {len(visible)} · {len(data)/1_048_576:.1f} MB</span>",
            unsafe_allow_html=True)

if ext in VIDEO_EXT:
    st.video(data, format=MIME[ext], loop=ss.loop, autoplay=autoplay)
else:
    st.audio(data, format=MIME[ext], loop=ss.loop, autoplay=autoplay)

with st.expander("Playlist", expanded=False):
    for i in visible:
        marker = "▶ " if i == ss.index else "   "
        st.text(f"{marker}{i + 1:02d}. {names[i]}")

st.divider()
st.caption("Built by Emmanuel Duodu · Python + Streamlit · "
           "Note: browsers play mp3, wav, ogg, m4a, mp4 and webm. mkv, avi and wmv files are not supported on the web.")
