"""DuoPlay Web - Emmanuel Duodu
A desktop-style media player for the browser, built with Streamlit.
The player runs entirely in the visitor's browser: files are opened with the browser's file picker or drag and drop,
played from local memory, and never uploaded to the server (so there is no Streamlit upload size limit).
"""
import streamlit as st
import streamlit.components.v1 as components

st.set_page_config(page_title="DuoPlay | Emmanuel Duodu", page_icon="\U0001F3B5", layout="wide", initial_sidebar_state="collapsed")

st.markdown(
    """
    <style>
      #MainMenu, footer, header [data-testid="stToolbar"]{visibility:hidden}
      [data-testid="stHeader"]{background:transparent;height:0}
      .stApp{background:radial-gradient(circle at 50% -10%,#2a1600 0%,#0b0b0d 55%)}
      .block-container{padding:1.2rem 1.2rem 0;max-width:1240px}
      iframe{border-radius:12px;box-shadow:0 24px 70px #000b,0 0 0 1px #2c2c34}
      .duo-foot{text-align:center;color:#8b8b98;font:12px/1.6 Inter,Arial,sans-serif;padding:14px 0 6px}
      .duo-foot b{color:#ffb04d}
    </style>
    """,
    unsafe_allow_html=True,
)

PLAYER_HTML = r'''<!doctype html><html><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<style>
:root{--o:#ff8800;--o2:#ffb04d;--bg:#0d0d0f;--bg2:#17171b;--bg3:#202026;--ln:#2c2c34;--tx:#ececf1;--mu:#8b8b98}
*{box-sizing:border-box;margin:0;padding:0}
html,body{height:100%;background:var(--bg);color:var(--tx);font:13px/1.35 Inter,"Segoe UI",system-ui,Arial,sans-serif;overflow:hidden;user-select:none}
#player{height:100%;display:flex;flex-direction:column;background:var(--bg);border:1px solid var(--ln);border-radius:10px;overflow:hidden;position:relative}
#titlebar{height:34px;display:flex;align-items:center;gap:6px;padding:0 10px;background:linear-gradient(#1d1d22,#141417);border-bottom:1px solid var(--ln)}
#titlebar .logo{width:20px;height:20px}
#titlebar .ttl{font-weight:600;letter-spacing:.02em;margin-right:8px}
#titlebar .ttl b{color:var(--o)}
#now{flex:1;text-align:center;color:var(--mu);white-space:nowrap;overflow:hidden;text-overflow:ellipsis;padding:0 10px}
.dots{display:flex;gap:6px}.dots i{width:10px;height:10px;border-radius:50%;background:#34343c;display:block}.dots i:nth-child(1){background:#ff5f57}.dots i:nth-child(2){background:#febc2e}.dots i:nth-child(3){background:#28c840}
#menubar{height:28px;display:flex;align-items:center;padding:0 6px;background:var(--bg2);border-bottom:1px solid var(--ln);position:relative;z-index:30}
.mb{position:relative}.mb>button{background:none;border:0;color:var(--tx);padding:5px 11px;font:inherit;border-radius:5px;cursor:pointer}
.mb>button:hover,.mb.open>button{background:var(--bg3);color:var(--o2)}
.dd{display:none;position:absolute;left:0;top:26px;min-width:230px;background:#1c1c22;border:1px solid var(--ln);border-radius:8px;padding:5px;box-shadow:0 14px 40px #000a}
.mb.open .dd{display:block}
.dd div{display:flex;justify-content:space-between;gap:20px;padding:6px 10px;border-radius:5px;cursor:pointer}
.dd div:hover{background:var(--o);color:#1a1000}.dd div span{color:var(--mu);font-size:11px}.dd div:hover span{color:#3a2200}
.dd hr{border:0;border-top:1px solid var(--ln);margin:4px 2px}
#main{flex:1;display:flex;min-height:0}
#stagewrap{flex:1;position:relative;background:#000;min-width:0}
video{width:100%;height:100%;object-fit:contain;background:#000;display:none}
#viz{position:absolute;inset:0;width:100%;height:100%}
#idle{position:absolute;inset:0;display:flex;flex-direction:column;align-items:center;justify-content:center;gap:14px;pointer-events:none;text-align:center}
#idle svg{width:128px;height:128px;filter:drop-shadow(0 0 28px #ff880055);animation:fl 4s ease-in-out infinite}
@keyframes fl{50%{transform:translateY(-8px)}}
#idle h2{font-size:22px;letter-spacing:.04em}#idle p{color:var(--mu)}#idle em{color:var(--o2);font-style:normal}
#bigplay{position:absolute;left:50%;top:50%;width:84px;height:84px;margin:-42px;border-radius:50%;background:#000a;display:flex;align-items:center;justify-content:center;opacity:0;transform:scale(.7);pointer-events:none;transition:.35s}
#bigplay.go{opacity:1;transform:scale(1.15);transition:0s}
#bigplay svg{width:42px;height:42px;fill:#fff}
#toast{position:absolute;left:14px;top:12px;background:#000c;color:#fff;border:1px solid var(--ln);padding:7px 12px;border-radius:7px;opacity:0;transition:.25s;pointer-events:none;z-index:6}
#toast.on{opacity:1}
#drop{position:absolute;inset:8px;border:2px dashed var(--o);border-radius:12px;background:#ff880018;display:none;align-items:center;justify-content:center;font-size:20px;color:var(--o2);z-index:50}
#side{width:280px;background:var(--bg2);border-left:1px solid var(--ln);display:flex;flex-direction:column}
#side.hide{display:none}
#side header{padding:10px 12px;display:flex;align-items:center;justify-content:space-between;border-bottom:1px solid var(--ln);font-weight:600}
#side header small{color:var(--mu);font-weight:400}
#q{margin:8px 10px;padding:7px 10px;background:var(--bg);border:1px solid var(--ln);border-radius:7px;color:var(--tx);font:inherit;outline:none;user-select:text}
#q:focus{border-color:var(--o)}
#list{flex:1;overflow:auto;padding:0 6px 6px}
.it{display:flex;align-items:center;gap:9px;padding:7px 8px;border-radius:7px;cursor:pointer;margin-bottom:2px}
.it:hover{background:var(--bg3)}.it.cur{background:#ff880022;outline:1px solid #ff880055}
.it .n{flex:1;min-width:0;white-space:nowrap;overflow:hidden;text-overflow:ellipsis}.it .d{color:var(--mu);font-size:11px;font-variant-numeric:tabular-nums}
.it .ic{width:16px;height:16px;fill:var(--o)}.it .x{opacity:0;color:var(--mu);padding:0 4px}.it:hover .x{opacity:1}.it .x:hover{color:#ff5f57}
.empty{color:var(--mu);text-align:center;padding:30px 14px;line-height:1.6}
#side footer{padding:8px;display:flex;gap:6px;border-top:1px solid var(--ln)}
.btn{background:var(--bg3);border:1px solid var(--ln);color:var(--tx);border-radius:7px;padding:7px 10px;font:inherit;cursor:pointer}
.btn:hover{border-color:var(--o);color:var(--o2)}.btn.pri{background:var(--o);color:#1a1000;border-color:var(--o);font-weight:600}.btn.pri:hover{background:var(--o2);color:#1a1000}
#ctrl{background:linear-gradient(#18181c,#111114);border-top:1px solid var(--ln);padding:8px 14px 10px}
#seekrow{display:flex;align-items:center;gap:10px}
.tm{font-variant-numeric:tabular-nums;color:var(--mu);width:48px;text-align:center}
#seekw{position:relative;flex:1;height:18px;display:flex;align-items:center}
input[type=range]{-webkit-appearance:none;appearance:none;background:transparent;width:100%;height:18px;cursor:pointer}
input[type=range]::-webkit-slider-runnable-track{height:5px;border-radius:3px;background:linear-gradient(90deg,var(--o) var(--p,0%),#34343c var(--p,0%))}
input[type=range]::-moz-range-track{height:5px;border-radius:3px;background:linear-gradient(90deg,var(--o) var(--p,0%),#34343c var(--p,0%))}
input[type=range]::-webkit-slider-thumb{-webkit-appearance:none;width:14px;height:14px;border-radius:50%;background:#fff;margin-top:-4.5px;box-shadow:0 0 0 3px #ff880055}
input[type=range]::-moz-range-thumb{width:14px;height:14px;border:0;border-radius:50%;background:#fff}
.mk{position:absolute;top:2px;width:3px;height:14px;background:#4cc2ff;border-radius:2px;display:none;pointer-events:none}
#tip{position:absolute;bottom:22px;background:#000d;color:#fff;padding:2px 7px;border-radius:5px;font-size:11px;display:none;pointer-events:none;transform:translateX(-50%)}
#btns{display:flex;align-items:center;gap:4px;margin-top:6px}
.ib{width:34px;height:34px;border-radius:8px;border:0;background:none;display:flex;align-items:center;justify-content:center;cursor:pointer;position:relative}
.ib svg{width:20px;height:20px;fill:#cfcfd8}.ib:hover{background:var(--bg3)}.ib:hover svg{fill:var(--o2)}
.ib.on svg{fill:var(--o)}.ib.on::after{content:"";position:absolute;bottom:3px;width:4px;height:4px;border-radius:50%;background:var(--o)}
.ib.big{width:44px;height:44px;background:var(--o);border-radius:50%}.ib.big svg{fill:#1a1000;width:24px;height:24px}.ib.big:hover{background:var(--o2)}.ib.big:hover svg{fill:#1a1000}
.sp{flex:1}
#rep1{position:absolute;right:3px;top:2px;font-size:9px;color:var(--o);font-weight:700}
#vol{width:90px}#volp{width:40px;color:var(--mu);font-size:11px;text-align:right}
select{background:var(--bg3);color:var(--tx);border:1px solid var(--ln);border-radius:6px;padding:5px 6px;font:inherit}
#status{height:24px;display:flex;align-items:center;justify-content:space-between;padding:0 12px;background:#0a0a0c;border-top:1px solid var(--ln);color:var(--mu);font-size:11px}
#status b{color:var(--o2);font-weight:600}
#splash{position:absolute;inset:0;z-index:100;background:radial-gradient(circle at 50% 42%,#2a1600,#0b0b0d 65%);display:flex;flex-direction:column;align-items:center;justify-content:center;gap:12px;transition:opacity .8s .9s;pointer-events:none}
#splash.out{opacity:0}#splash svg{width:110px;height:110px;animation:pop 1.1s cubic-bezier(.2,1.4,.4,1)}
@keyframes pop{from{transform:scale(.2) rotate(-25deg);opacity:0}}
#splash h1{font-size:34px;letter-spacing:.06em;animation:rise .9s .3s both}#splash p{color:var(--o2);letter-spacing:.16em;font-size:12px;text-transform:uppercase;animation:rise .9s .55s both}
@keyframes rise{from{transform:translateY(14px);opacity:0}}
.modal{position:absolute;inset:0;background:#000b;z-index:80;display:none;align-items:center;justify-content:center}
.modal.on{display:flex}.card{background:var(--bg2);border:1px solid var(--ln);border-radius:12px;padding:20px 24px;min-width:320px;max-width:420px;box-shadow:0 20px 60px #000}
.card h3{margin-bottom:12px;color:var(--o2)}.card .row{display:flex;align-items:center;gap:10px;margin:9px 0}.card .row label{width:64px;color:var(--mu)}
.card p{color:var(--mu);line-height:1.6;margin:6px 0}.card .acts{display:flex;gap:6px;justify-content:flex-end;margin-top:14px;flex-wrap:wrap}
#list::-webkit-scrollbar{width:8px}#list::-webkit-scrollbar-thumb{background:#34343c;border-radius:4px}
@media(max-width:700px){#side{position:absolute;right:0;top:62px;bottom:120px;width:240px;z-index:20}#vol,#volp{display:none}}
:root.light{--bg:#f4f4f7;--bg2:#ffffff;--bg3:#e9e9ef;--ln:#d5d5de;--tx:#18181c;--mu:#6b6b78;--o:#ec7a00}
.light #titlebar,.light #ctrl{background:linear-gradient(#ffffff,#ececf1)}
.light #status{background:#ececf1}
.light .dd,.light .card{background:#ffffff}
.light .dd,.light .card{box-shadow:0 14px 40px #0003}
.light .ib:not(.big) svg{fill:#3a3a44}
.light .ib:not(.big):hover svg{fill:var(--o)}
.light #stagewrap{background:#f1f1f5}
.light video{background:#000}
.light #splash{background:radial-gradient(circle at 50% 42%,#ffe2bd,#f4f4f7 65%)}
.light #list::-webkit-scrollbar-thumb{background:#c9c9d3}
.light .modal{background:#fffb}
</style></head><body>
<div id="player">
 <div id="titlebar"><svg class="logo" viewBox="0 0 64 64"><use href="#cone"/></svg><span class="ttl">Duo<b>Play</b></span><span id="now">DuoPlay media player</span><button class="ib" id="theme" data-a="theme" title="Light / dark (T)" style="width:28px;height:28px"></button><div class="dots"><i></i><i></i><i></i></div></div>
 <div id="menubar">
  <div class="mb"><button>Media</button><div class="dd">
   <div data-a="open">Open File(s)…<span>O</span></div><div data-a="folder">Open Folder…</div><hr><div data-a="clear">Clear playlist</div></div></div>
  <div class="mb"><button>Playback</button><div class="dd">
   <div data-a="play">Play / Pause<span>Space</span></div><div data-a="stop">Stop</div><div data-a="prev">Previous<span>P</span></div><div data-a="next">Next<span>N</span></div><hr>
   <div data-a="ab">Set A–B loop<span>B</span></div><div data-a="faster">Faster<span>]</span></div><div data-a="slower">Slower<span>[</span></div><div data-a="normal">Normal speed</div><hr>
   <div data-a="sleep15">Sleep timer: 15 min</div><div data-a="sleep30">Sleep timer: 30 min</div><div data-a="sleep60">Sleep timer: 60 min</div><div data-a="sleepoff">Sleep timer off</div></div></div>
  <div class="mb"><button>Audio</button><div class="dd">
   <div data-a="eq">Equalizer…<span>E</span></div><div data-a="mute">Mute<span>M</span></div><div data-a="vizmode">Change visualization<span>V</span></div></div></div>
  <div class="mb"><button>Video</button><div class="dd">
   <div data-a="fs">Fullscreen<span>F</span></div><div data-a="snap">Take snapshot<span>S</span></div><div data-a="sub">Add subtitle file…</div><div data-a="nosub">Remove subtitles</div></div></div>
  <div class="mb"><button>View</button><div class="dd">
   <div data-a="pl">Playlist<span>L</span></div><div data-a="theme">Light / dark theme<span>T</span></div></div></div>
  <div class="mb"><button>Help</button><div class="dd">
   <div data-a="keys">Keyboard shortcuts</div><div data-a="about">About DuoPlay</div></div></div>
 </div>
 <div id="main">
  <div id="stagewrap">
   <video id="v" playsinline preload="metadata"></video>
   <canvas id="viz"></canvas>
   <div id="idle"><svg viewBox="0 0 64 64"><use href="#cone"/></svg><h2>DuoPlay</h2><p>Drop audio or video here, or press <em>Open</em>.<br>Your files stay in your browser.</p></div>
   <div id="bigplay"><svg viewBox="0 0 24 24"><path id="bp" d="M8 5v14l11-7z"/></svg></div>
   <div id="toast"></div><div id="drop">Drop files to add them to the playlist</div>
  </div>
  <aside id="side"><header>Playlist <small id="cnt">0 items</small></header>
   <input id="q" placeholder="Search playlist…"><div id="list"></div>
   <footer><button class="btn pri" data-a="open">+ Add files</button><button class="btn" data-a="folder">Folder</button><button class="btn" data-a="clear">Clear</button></footer></aside>
 </div>
 <div id="ctrl">
  <div id="seekrow"><span class="tm" id="cur">0:00</span><div id="seekw"><input id="seek" type="range" min="0" max="1000" value="0"><div class="mk" id="mA"></div><div class="mk" id="mB"></div><div id="tip"></div></div><span class="tm" id="dur">0:00</span></div>
  <div id="btns">
   <button class="ib" data-ic="shuffle" data-a="shuffle" title="Shuffle (H)"></button>
   <button class="ib" data-ic="prev" data-a="prev" title="Previous (P)"></button>
   <button class="ib big" id="pp" data-ic="play" data-a="play" title="Play / Pause (Space)"></button>
   <button class="ib" data-ic="stop" data-a="stop" title="Stop"></button>
   <button class="ib" data-ic="next" data-a="next" title="Next (N)"></button>
   <button class="ib" id="rep" data-ic="repeat" data-a="repeat" title="Repeat (R)"><span id="rep1"></span></button>
   <span class="sp"></span>
   <select id="spd" title="Playback speed"><option value=".5">0.5×</option><option value=".75">0.75×</option><option value="1" selected>1.0×</option><option value="1.25">1.25×</option><option value="1.5">1.5×</option><option value="2">2.0×</option></select>
   <button class="ib" data-ic="eq" data-a="eq" title="Equalizer (E)"></button>
   <button class="ib" data-ic="cam" data-a="snap" title="Snapshot (S)"></button>
   <button class="ib" data-ic="pl" data-a="pl" title="Playlist (L)"></button>
   <button class="ib" id="mu" data-ic="vol" data-a="mute" title="Mute (M)"></button>
   <input id="vol" type="range" min="0" max="200" value="100" title="Volume (up to 200%)"><span id="volp">100%</span>
   <button class="ib" data-ic="fs" data-a="fs" title="Fullscreen (F)"></button>
  </div>
 </div>
 <div id="status"><span id="st">Ready</span><span>Built by <b>Emmanuel Duodu</b> · DuoPlay Web</span></div>
 <div class="modal" id="mEq"><div class="card"><h3>Equalizer</h3>
  <div class="row"><label>Bass</label><input type="range" id="eb" min="-12" max="12" value="0"><span id="ebv">0 dB</span></div>
  <div class="row"><label>Mid</label><input type="range" id="em" min="-12" max="12" value="0"><span id="emv">0 dB</span></div>
  <div class="row"><label>Treble</label><input type="range" id="et" min="-12" max="12" value="0"><span id="etv">0 dB</span></div>
  <div class="acts"><button class="btn" data-p="0,0,0">Flat</button><button class="btn" data-p="8,0,-2">Bass boost</button><button class="btn" data-p="-2,4,3">Vocal</button><button class="btn" data-p="-3,0,8">Treble boost</button><button class="btn pri" data-close>Done</button></div></div></div>
 <div class="modal" id="mAbout"><div class="card"><h3>DuoPlay Web</h3><p>A browser media player with playlist, equalizer, visualizer, subtitles, A–B loop, snapshots and a light/dark theme.</p><p><b style="color:var(--o2)">Built by Emmanuel Duodu</b><br>Python · Streamlit · Web Audio API</p><p>Files never leave your device; they are played from your browser's memory.</p><div class="acts"><button class="btn pri" data-close>Close</button></div></div></div>
 <div class="modal" id="mKeys"><div class="card"><h3>Keyboard shortcuts</h3><p>Space play/pause · ←/→ seek 5 s · Shift+←/→ 30 s<br>↑/↓ volume · M mute · F fullscreen · N/P next/previous<br>[ / ] speed · B A–B loop · S snapshot · E equalizer<br>L playlist · V visualization · R repeat · H shuffle · T theme</p><div class="acts"><button class="btn pri" data-close>Close</button></div></div></div>
 <div id="splash"><svg viewBox="0 0 64 64"><use href="#cone"/></svg><h1>DuoPlay</h1><p>Built by Emmanuel Duodu</p></div>
</div>
<svg width="0" height="0" style="position:absolute"><defs><g id="cone">
 <path d="M32 6 L58 56 Q32 62 6 56 Z" fill="#ff8800"/><path d="M32 6 L58 56 Q32 62 6 56 Z" fill="url(#g1)"/>
 <path d="M23 26 L41 26 L44 33 L20 33Z M17 40 L47 40 L50 47 L14 47Z" fill="#fff" opacity=".93"/>
 <path d="M10 56 Q32 66 54 56 L56 60 Q32 70 8 60Z" fill="#cc6a00"/></g>
 <linearGradient id="g1" x1="0" x2="1"><stop offset="0" stop-color="#fff" stop-opacity=".25"/><stop offset=".6" stop-color="#fff" stop-opacity="0"/></linearGradient></defs></svg>
<input type="file" id="fi" multiple accept="audio/*,video/*,.mkv,.flac,.m4a,.opus" hidden>
<input type="file" id="fd" webkitdirectory multiple hidden>
<input type="file" id="fs_" accept=".srt,.vtt" hidden>
<script>
const $=id=>document.getElementById(id), v=$('v'), cv=$('viz'), g=cv.getContext('2d');
const IC={play:'M8 5v14l11-7z',pause:'M6 5h4v14H6zm8 0h4v14h-4z',stop:'M6 6h12v12H6z',next:'M6 18l8.5-6L6 6v12zM16 6v12h2V6h-2z',prev:'M6 6h2v12H6zm3.5 6l8.5 6V6z',
shuffle:'M10.6 9.2L5.4 4 4 5.4l5.2 5.2 1.4-1.4zM14.5 4l2 2L4 18.6 5.4 20 18 7.5l2 2V4h-5.5zm.3 9.4l-1.4 1.4 3.1 3.1-2 2H20v-5.5l-2 2-3.2-3z',
repeat:'M7 7h10v3l4-4-4-4v3H5v6h2V7zm10 10H7v-3l-4 4 4 4v-3h12v-6h-2v4z',vol:'M3 9v6h4l5 5V4L7 9H3zm13.5 3A4.5 4.5 0 0014 7.97v8.05c1.5-.73 2.5-2.25 2.5-4.02z',
mute:'M16.5 12A4.5 4.5 0 0014 7.97v2.21l2.45 2.45c.03-.2.05-.41.05-.63zM19 12c0 .94-.2 1.82-.54 2.64l1.51 1.51A8.8 8.8 0 0021 12c0-4.28-3-7.86-7-8.77v2.06c2.9.86 5 3.54 5 6.71zM4.27 3L3 4.27 7.73 9H3v6h4l5 5v-6.73l4.25 4.25c-.67.52-1.42.93-2.25 1.18v2.06a9 9 0 003.69-1.81L19.73 21 21 19.73l-9-9L4.27 3zM12 4L9.91 6.09 12 8.18V4z',
fs:'M7 14H5v5h5v-2H7v-3zm-2-4h2V7h3V5H5v5zm12 7h-3v2h5v-5h-2v3zM14 5v2h3v3h2V5h-5z',cam:'M12 15.2a3.2 3.2 0 100-6.4 3.2 3.2 0 000 6.4zM9 2L7.2 4H4a2 2 0 00-2 2v12a2 2 0 002 2h16a2 2 0 002-2V6a2 2 0 00-2-2h-3.2L15 2H9z',
pl:'M3 13h2v-2H3v2zm0 4h2v-2H3v2zm0-8h2V7H3v2zm4 4h14v-2H7v2zm0 4h14v-2H7v2zM7 7v2h14V7H7z',eq:'M10 20h4V4h-4v16zm-6 0h4v-8H4v8zM16 9v11h4V9h-4z',music:'M12 3v10.55A4 4 0 1014 17V7h4V3h-6z',film:'M18 4l2 4h-3l-2-4h-2l2 4h-3l-2-4H8l2 4H7L5 4H4a2 2 0 00-2 2v12a2 2 0 002 2h16a2 2 0 002-2V4h-4z'};
IC.moon='M12 3a9 9 0 109 9c0-.46-.04-.92-.1-1.36a5.4 5.4 0 01-4.4 2.26 5.4 5.4 0 01-5.4-5.4c0-1.81.89-3.42 2.26-4.4A9.4 9.4 0 0012 3z';
IC.sun='M12 7a5 5 0 100 10 5 5 0 000-10zM2 13h2v-2H2v2zm18 0h2v-2h-2v2zM11 2v2h2V2h-2zm0 18v2h2v-2h-2zM5.99 4.58L4.58 5.99l1.41 1.42 1.42-1.42-1.42-1.41zm12.02 12.01l-1.42 1.42 1.42 1.41 1.41-1.41-1.41-1.42zM18.01 7.41l1.41-1.42-1.41-1.41-1.42 1.41 1.42 1.42zM5.99 19.42l1.42-1.41-1.42-1.42-1.41 1.42 1.41 1.41z';
const svg=(k,c)=>'<svg viewBox="0 0 24 24"'+(c?' class="'+c+'"':'')+'><path d="'+IC[k]+'"/></svg>';
document.querySelectorAll('[data-ic]').forEach(b=>b.insertAdjacentHTML('afterbegin',svg(b.dataset.ic)));
const VEXT=/\.(mp4|m4v|webm|mov|ogv|mkv)$/i, AEXT=/\.(mp3|wav|ogg|oga|flac|m4a|aac|opus)$/i;
let list=[],cur=-1,shuffle=false,rep=0,abA=null,abB=null,vizMode=0,sleepT=null,filter='',drag=false,subUrl=[];
const isLight=()=>document.documentElement.classList.contains('light');
const fmt=s=>{if(!isFinite(s))return'0:00';s=Math.floor(s);const h=Math.floor(s/3600),m=Math.floor(s%3600/60),x=s%60;return(h?h+':'+String(m).padStart(2,'0'):m)+':'+String(x).padStart(2,'0')};
let tt;function toast(t){const e=$('toast');e.textContent=t;e.classList.add('on');clearTimeout(tt);tt=setTimeout(()=>e.classList.remove('on'),1500)}
function status(t){$('st').textContent=t}
let ac,an,gain,fb,fm,ft,freq;
function initAudio(){if(ac)return;try{ac=new(window.AudioContext||window.webkitAudioContext)();const s=ac.createMediaElementSource(v);
 fb=ac.createBiquadFilter();fb.type='lowshelf';fb.frequency.value=120;fm=ac.createBiquadFilter();fm.type='peaking';fm.frequency.value=1000;fm.Q.value=.8;ft=ac.createBiquadFilter();ft.type='highshelf';ft.frequency.value=6000;
 gain=ac.createGain();an=ac.createAnalyser();an.fftSize=512;an.smoothingTimeConstant=.82;freq=new Uint8Array(an.frequencyBinCount);
 s.connect(fb);fb.connect(fm);fm.connect(ft);ft.connect(gain);gain.connect(an);an.connect(ac.destination);setVol()}catch(e){ac=null}}
function setVol(){const p=+$('vol').value;$('volp').textContent=p+'%';$('vol').style.setProperty('--p',p/2+'%');if(gain){gain.gain.value=v.muted?0:p/100;v.volume=1}else v.volume=Math.min(1,p/100);
 $('mu').innerHTML=svg(v.muted||p==0?'mute':'vol')}
function addFiles(files){const arr=[...files].filter(f=>VEXT.test(f.name)||AEXT.test(f.name)||/^(audio|video)\//.test(f.type));
 if(!arr.length){toast('No playable audio or video files found');return}
 arr.sort((a,b)=>a.name.localeCompare(b.name,undefined,{numeric:true}));
 const first=list.length;arr.forEach(f=>{const url=URL.createObjectURL(f),isV=VEXT.test(f.name)||f.type.startsWith('video/');const it={name:f.name.replace(/\.[^.]+$/,''),url,isV,dur:0,size:f.size};list.push(it);
  const t=document.createElement(isV?'video':'audio');t.preload='metadata';t.onloadedmetadata=()=>{it.dur=t.duration;render()};t.src=url});
 render();toast(arr.length+' item'+(arr.length>1?'s':'')+' added');if(cur<0)play(first)}
function render(){const box=$('list');const idx=list.map((x,i)=>i).filter(i=>list[i].name.toLowerCase().includes(filter));
 $('cnt').textContent=list.length+' item'+(list.length==1?'':'s');
 if(!list.length){box.innerHTML='<div class="empty">Playlist is empty.<br>Add files or drag and drop them here.</div>';return}
 box.innerHTML=idx.map(i=>'<div class="it'+(i==cur?' cur':'')+'" data-i="'+i+'">'+svg(list[i].isV?'film':'music','ic')+'<span class="n" title="'+list[i].name.replace(/"/g,'')+'">'+(i+1)+'. '+list[i].name.replace(/</g,'&lt;')+'</span><span class="d">'+(list[i].dur?fmt(list[i].dur):'')+'</span><span class="x" data-x="'+i+'">✕</span></div>').join('')}
$('list').onclick=e=>{const x=e.target.dataset.x;if(x!==undefined){remove(+x);return}const it=e.target.closest('.it');if(it)play(+it.dataset.i)};
function remove(i){URL.revokeObjectURL(list[i].url);list.splice(i,1);if(i==cur){cur=-1;v.removeAttribute('src');v.load();if(list.length)play(Math.min(i,list.length-1));else{stopUi()}}else if(i<cur)cur--;render()}
function stopUi(){$('now').textContent='DuoPlay media player';status('Ready');v.style.display='none';$('idle').style.display='flex';setPP();document.title='DuoPlay'}
function play(i){if(i<0||i>=list.length)return;initAudio();if(ac&&ac.state==='suspended')ac.resume();cur=i;const it=list[i];abA=abB=null;markers();clearSubs();
 v.src=it.url;v.playbackRate=+$('spd').value;v.play().catch(()=>{});v.style.display=it.isV?'block':'none';$('idle').style.display='none';
 $('now').textContent=it.name;document.title=it.name+' · DuoPlay';render();
 const el=$('list').querySelector('.cur');if(el)el.scrollIntoView({block:'nearest'});
 if('mediaSession'in navigator){navigator.mediaSession.metadata=new MediaMetadata({title:it.name,artist:'DuoPlay · Emmanuel Duodu'})}}
function nextIdx(d){if(!list.length)return-1;if(shuffle&&list.length>1){let r;do{r=Math.floor(Math.random()*list.length)}while(r==cur);return r}
 let n=cur+d;if(n>=list.length)return rep==1?0:-1;if(n<0)return rep==1?list.length-1:0;return n}
function setPP(){const p=!v.paused&&!v.ended;$('pp').innerHTML=svg(p?'pause':'play');$('bp').setAttribute('d',IC[p?'pause':'play'])}
function toggle(){if(cur<0){if(list.length)play(0);else $('fi').click();return}initAudio();if(ac&&ac.state==='suspended')ac.resume();v.paused?v.play():v.pause();bump()}
function bump(){const b=$('bigplay');b.classList.remove('go');void b.offsetWidth;b.classList.add('go');setTimeout(()=>b.classList.remove('go'),60)}
v.onplay=v.onpause=setPP;
v.onended=()=>{setPP();if(rep==2){v.currentTime=0;v.play();return}const n=nextIdx(1);if(n>=0)play(n);else status('Playlist finished')};
v.onerror=()=>{if(cur<0)return;toast("Your browser can't play this format");status('Unsupported format: '+list[cur].name)};
v.onloadedmetadata=()=>{const it=list[cur];if(!it)return;it.dur=v.duration;$('dur').textContent=fmt(v.duration);const r=it.isV&&v.videoWidth?v.videoWidth+'×'+v.videoHeight+' · ':'';status(r+(it.isV?'Video':'Audio')+' · '+(it.size/1048576).toFixed(1)+' MB · Playing');render()};
v.ontimeupdate=()=>{if(abA!=null&&abB!=null&&v.currentTime>=abB)v.currentTime=abA;if(!drag&&v.duration){const p=v.currentTime/v.duration*1000;$('seek').value=p;$('seek').style.setProperty('--p',p/10+'%')}$('cur').textContent=fmt(v.currentTime)};
$('seek').oninput=e=>{drag=true;const p=e.target.value;e.target.style.setProperty('--p',p/10+'%');if(v.duration)$('cur').textContent=fmt(v.duration*p/1000)};
$('seek').onchange=e=>{if(v.duration)v.currentTime=v.duration*e.target.value/1000;drag=false};
$('seek').onmousemove=e=>{const r=$('seek').getBoundingClientRect(),f=Math.max(0,Math.min(1,(e.clientX-r.left)/r.width)),t=$('tip');t.style.display='block';t.style.left=f*100+'%';t.textContent=fmt((v.duration||0)*f)};
$('seek').onmouseleave=()=>$('tip').style.display='none';
$('vol').oninput=()=>{v.muted=false;setVol()};
$('spd').onchange=()=>{v.playbackRate=+$('spd').value;toast('Speed '+$('spd').value+'×')};
function markers(){[['mA',abA],['mB',abB]].forEach(([id,t])=>{const e=$(id);if(t==null||!v.duration){e.style.display='none'}else{e.style.display='block';e.style.left='calc('+t/v.duration*100+'% - 1px)'}})}
function ab(){if(!v.duration)return;if(abA==null){abA=v.currentTime;toast('A set at '+fmt(abA))}else if(abB==null){abB=v.currentTime;if(abB<=abA){abB=null;return}toast('Looping A–B');v.currentTime=abA}else{abA=abB=null;toast('A–B loop cleared')}markers()}
function snap(){if(cur<0||!list[cur].isV||!v.videoWidth){toast('Snapshots need a playing video');return}const c=document.createElement('canvas');c.width=v.videoWidth;c.height=v.videoHeight;c.getContext('2d').drawImage(v,0,0);
 c.toBlob(b=>{const a=document.createElement('a');a.href=URL.createObjectURL(b);a.download='duoplay-'+list[cur].name+'-'+Math.floor(v.currentTime)+'s.png';a.click();toast('Snapshot saved')})}
function fs(){const p=$('player');if(document.fullscreenElement){document.exitFullscreen()}else if(p.requestFullscreen){p.requestFullscreen().catch(()=>toast('Fullscreen is blocked here. Open the app in its own tab.'))}else toast('Fullscreen not supported')}
function clearSubs(){v.querySelectorAll('track').forEach(t=>t.remove());subUrl.forEach(u=>URL.revokeObjectURL(u));subUrl=[]}
function addSub(f){const r=new FileReader();r.onload=()=>{let t=String(r.result);if(!/^WEBVTT/.test(t))t='WEBVTT\n\n'+t.replace(/\r/g,'').replace(/(\d+:\d+:\d+),(\d+)/g,'$1.$2');
 const u=URL.createObjectURL(new Blob([t],{type:'text/vtt'}));subUrl.push(u);const tr=document.createElement('track');tr.kind='subtitles';tr.label=f.name;tr.src=u;tr.default=true;v.appendChild(tr);setTimeout(()=>{if(v.textTracks[0])v.textTracks[0].mode='showing'},100);toast('Subtitles loaded')};r.readAsText(f)}
function setEq(b,m,t){$('eb').value=b;$('em').value=m;$('et').value=t;eqApply()}
function eqApply(){initAudio();const b=+$('eb').value,m=+$('em').value,t=+$('et').value;$('ebv').textContent=b+' dB';$('emv').textContent=m+' dB';$('etv').textContent=t+' dB';if(fb){fb.gain.value=b;fm.gain.value=m;ft.gain.value=t}}
['eb','em','et'].forEach(i=>$(i).oninput=eqApply);
document.querySelectorAll('[data-p]').forEach(b=>b.onclick=()=>setEq(...b.dataset.p.split(',').map(Number)));
document.querySelectorAll('[data-close]').forEach(b=>b.onclick=()=>b.closest('.modal').classList.remove('on'));
document.querySelectorAll('.modal').forEach(m=>m.onclick=e=>{if(e.target===m)m.classList.remove('on')});
function sleep(min){clearTimeout(sleepT);if(!min){toast('Sleep timer off');return}sleepT=setTimeout(()=>{v.pause();toast('Sleep timer: paused')},min*60000);toast('Pausing in '+min+' min')}
function setTheme(light){document.documentElement.classList.toggle('light',light);$('theme').innerHTML=svg(light?'moon':'sun');try{localStorage.setItem('duoplay-theme',light?'light':'dark')}catch(e){}}
function act(a){switch(a){
 case'open':$('fi').click();break;case'folder':$('fd').click();break;
 case'clear':list.forEach(i=>URL.revokeObjectURL(i.url));list=[];cur=-1;v.removeAttribute('src');v.load();stopUi();render();$('dur').textContent=$('cur').textContent='0:00';$('seek').value=0;$('seek').style.setProperty('--p','0%');break;
 case'play':toggle();break;case'stop':v.pause();v.currentTime=0;status('Stopped');break;
 case'prev':if(v.currentTime>3){v.currentTime=0}else{const n=nextIdx(-1);if(n>=0)play(n)}break;
 case'next':{const n=nextIdx(1);if(n>=0)play(n);else toast('End of playlist')}break;
 case'shuffle':shuffle=!shuffle;document.querySelector('[data-a=shuffle]').classList.toggle('on',shuffle);toast('Shuffle '+(shuffle?'on':'off'));break;
 case'repeat':rep=(rep+1)%3;$('rep').classList.toggle('on',rep>0);$('rep1').textContent=rep==2?'1':'';toast(['Repeat off','Repeat all','Repeat one'][rep]);break;
 case'ab':ab();break;case'faster':case'slower':{const o=[...$('spd').options].map(x=>+x.value);let i=o.indexOf(+$('spd').value);i=Math.max(0,Math.min(o.length-1,i+(a=='faster'?1:-1)));$('spd').value=o[i];$('spd').onchange()}break;
 case'normal':$('spd').value=1;$('spd').onchange();break;
 case'sleep15':sleep(15);break;case'sleep30':sleep(30);break;case'sleep60':sleep(60);break;case'sleepoff':sleep(0);break;
 case'eq':$('mEq').classList.add('on');break;case'mute':v.muted=!v.muted;setVol();toast(v.muted?'Muted':'Unmuted');break;
 case'vizmode':vizMode=(vizMode+1)%3;toast(['Spectrum bars','Circular spectrum','Waveform'][vizMode]);break;
 case'fs':fs();break;case'snap':snap();break;case'sub':$('fs_').click();break;case'nosub':clearSubs();toast('Subtitles removed');break;
 case'theme':setTheme(!isLight());toast(isLight()?'Light theme':'Dark theme');break;
 case'pl':$('side').classList.toggle('hide');break;case'keys':$('mKeys').classList.add('on');break;case'about':$('mAbout').classList.add('on');break}}
document.querySelectorAll('[data-a]').forEach(b=>b.addEventListener('click',e=>{e.stopPropagation();act(b.dataset.a);document.querySelectorAll('.mb.open').forEach(m=>m.classList.remove('open'))}));
document.querySelectorAll('.mb>button').forEach(b=>b.onclick=e=>{e.stopPropagation();const m=b.parentNode,o=m.classList.contains('open');document.querySelectorAll('.mb.open').forEach(x=>x.classList.remove('open'));if(!o)m.classList.add('open')});
document.addEventListener('click',()=>document.querySelectorAll('.mb.open').forEach(m=>m.classList.remove('open')));
$('fi').onchange=e=>{addFiles(e.target.files);e.target.value=''};$('fd').onchange=e=>{addFiles(e.target.files);e.target.value=''};
$('fs_').onchange=e=>{if(e.target.files[0])addSub(e.target.files[0]);e.target.value=''};
$('q').oninput=e=>{filter=e.target.value.toLowerCase();render()};
$('stagewrap').onclick=e=>{if(e.target.closest('#toast'))return;toggle()};$('stagewrap').ondblclick=fs;
cv.addEventListener('click',()=>{if(cur>=0&&!list[cur].isV)vizMode=(vizMode+1)%3});
let dc=0;addEventListener('dragenter',e=>{e.preventDefault();dc++;$('drop').style.display='flex'});addEventListener('dragleave',e=>{dc--;if(dc<=0){dc=0;$('drop').style.display='none'}});
addEventListener('dragover',e=>e.preventDefault());addEventListener('drop',e=>{e.preventDefault();dc=0;$('drop').style.display='none';if(e.dataTransfer.files.length)addFiles(e.dataTransfer.files)});
addEventListener('keydown',e=>{if(e.target.id==='q'||e.ctrlKey||e.metaKey)return;const k=e.key;let h=true;
 if(k===' '||k==='k')toggle();else if(k==='ArrowRight')v.currentTime+=e.shiftKey?30:5;else if(k==='ArrowLeft')v.currentTime-=e.shiftKey?30:5;
 else if(k==='ArrowUp'){$('vol').value=Math.min(200,+$('vol').value+5);setVol()}else if(k==='ArrowDown'){$('vol').value=Math.max(0,+$('vol').value-5);setVol()}
 else{const m={m:'mute',f:'fs',n:'next',p:'prev',s:'snap',e:'eq',l:'pl',v:'vizmode',r:'repeat',h:'shuffle',b:'ab',t:'theme',o:'open','[':'slower',']':'faster'}[k.toLowerCase()];if(m)act(m);else h=false}
 if(h)e.preventDefault()});
if('mediaSession'in navigator){[['play',()=>v.play()],['pause',()=>v.pause()],['nexttrack',()=>act('next')],['previoustrack',()=>act('prev')]].forEach(([a,f])=>{try{navigator.mediaSession.setActionHandler(a,f)}catch(e){}})}
let T=0,W=0,H=0;
function fit(){const d=devicePixelRatio||1,r=cv.getBoundingClientRect();W=r.width;H=r.height;cv.width=W*d;cv.height=H*d;g.setTransform(d,0,0,d,0,0)}
new ResizeObserver(fit).observe($('stagewrap'));fit();
function frame(){T+=.016;g.clearRect(0,0,W,H);
 const showViz=cur>=0&&!list[cur].isV;
 if(showViz){const L=isLight();g.fillStyle=L?'#f1f1f5':'#0b0b0e';g.fillRect(0,0,W,H);const gr=g.createRadialGradient(W/2,H/2,10,W/2,H/2,Math.max(W,H)*.7);gr.addColorStop(0,L?'#ffb04d33':'#2a160055');gr.addColorStop(1,'#00000000');g.fillStyle=gr;g.fillRect(0,0,W,H);
  const playing=!v.paused;let n=64,d=new Uint8Array(n),wv=null;
  if(an&&playing){an.getByteFrequencyData(freq);for(let i=0;i<n;i++)d[i]=freq[Math.floor(i*.75)+1];if(vizMode==2){wv=new Uint8Array(an.fftSize);an.getByteTimeDomainData(wv)}}
  else for(let i=0;i<n;i++)d[i]=playing?0:12+8*Math.sin(T*2+i*.4);
  if(vizMode==0){const bw=W/n;for(let i=0;i<n;i++){const h=Math.max(3,d[i]/255*H*.7);const gg=g.createLinearGradient(0,H,0,H-h);gg.addColorStop(0,'#ff8800');gg.addColorStop(1,L?'#ffb04d':'#ffd08a');g.fillStyle=gg;g.fillRect(i*bw+2,H-h-26,bw-4,h);g.fillStyle=L?'#00000012':'#ffffff18';g.fillRect(i*bw+2,H-26+3,bw-4,Math.min(h*.25,30))}}
  else if(vizMode==1){const cx=W/2,cy=H/2,r0=Math.min(W,H)*.18;let bass=0;for(let i=0;i<8;i++)bass+=d[i];bass/=8*255;
   g.save();g.translate(cx,cy);g.rotate(T*.15);for(let i=0;i<n*2;i++){const a=i/(n*2)*6.2832,val=d[i<n?i:2*n-1-i]/255,l=6+val*Math.min(W,H)*.28;g.strokeStyle='hsl('+(28+val*20)+',100%,'+((L?45:50)+val*(L?10:25))+'%)';g.lineWidth=2.4;g.beginPath();g.moveTo(Math.cos(a)*(r0+bass*14),Math.sin(a)*(r0+bass*14));g.lineTo(Math.cos(a)*(r0+bass*14+l),Math.sin(a)*(r0+bass*14+l));g.stroke()}g.restore();
   g.save();g.translate(cx,cy);const s=(r0*1.25+bass*22)/32;g.scale(s,s);g.translate(-32,-32);g.fillStyle='#ff8800';g.beginPath();g.moveTo(32,6);g.lineTo(58,56);g.quadraticCurveTo(32,62,6,56);g.closePath();g.fill();g.fillStyle='#fff';g.fillRect(23,26,18,7);g.fillRect(17,40,30,7);g.restore()}
  else{g.strokeStyle='#ff8800';g.lineWidth=2.5;g.shadowColor='#ff8800';g.shadowBlur=14;g.beginPath();for(let i=0;i<W;i+=3){const k=Math.floor(i/W*(wv?wv.length:64));const y=H/2+(wv?(wv[k]-128)/128*H*.38:Math.sin(i*.02+T*2)*10);i?g.lineTo(i,y):g.moveTo(i,y)}g.stroke();g.shadowBlur=0}
  g.fillStyle=L?'#00000099':'#ffffff99';g.font='600 15px Inter,Arial';g.textAlign='center';g.fillText(list[cur].name,W/2,26)}
 requestAnimationFrame(frame)}
frame();
document.addEventListener('visibilitychange',()=>{if(!document.hidden&&ac&&ac.state==='suspended'&&!v.paused)ac.resume()});
let saved=null;try{saved=localStorage.getItem('duoplay-theme')}catch(e){}setTheme(saved==='light');
setVol();render();setPP();setTimeout(()=>$('splash').classList.add('out'),1700);setTimeout(()=>$('splash').remove(),3000);
</script></body></html>'''

components.html(PLAYER_HTML, height=740, scrolling=False)
st.markdown(
    "<div class='duo-foot'>Built by <b>Emmanuel Duodu</b> \u00b7 Python + Streamlit \u00b7 "
    "Plays mp3, wav, ogg, flac, m4a, mp4, webm and mov. mkv, avi and wmv depend on your browser. "
    "Your files stay on your device.</div>",
    unsafe_allow_html=True,
)
