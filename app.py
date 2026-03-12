import streamlit as st
import streamlit.components.v1 as components

st.set_page_config(
    page_title="MOTUL — Spin & Win",
    page_icon="🏎️",
    layout="centered",
    initial_sidebar_state="collapsed",
)

# Hide Streamlit default chrome
st.markdown("""
<style>
    #MainMenu, header, footer { visibility: hidden; }
    .block-container { padding: 0 !important; max-width: 100% !important; }
    [data-testid="stAppViewContainer"] { background: #111111; }
    [data-testid="stVerticalBlock"] { gap: 0 !important; }
</style>
""", unsafe_allow_html=True)

WHEEL_HTML = """
<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1.0">
<link href="https://fonts.googleapis.com/css2?family=Barlow+Condensed:wght@700;900&family=Barlow:wght@400;500;600&display=swap" rel="stylesheet">
<style>
  :root {
    --red: #d0021b; --red-dark: #9b0013; --red-light: #ff1a32;
    --gold: #c9a84c; --gold-light: #f0d080;
  }
  * { margin: 0; padding: 0; box-sizing: border-box; }
  html, body {
    background: #111111;
    font-family: 'Barlow', sans-serif;
    color: #fff;
    min-height: 100vh;
    overflow-x: hidden;
  }
  body::before {
    content: '';
    position: fixed; inset: 0;
    background-image:
      repeating-linear-gradient(0deg, transparent, transparent 39px, rgba(255,255,255,0.018) 39px, rgba(255,255,255,0.018) 40px),
      repeating-linear-gradient(90deg, transparent, transparent 39px, rgba(255,255,255,0.018) 39px, rgba(255,255,255,0.018) 40px);
    pointer-events: none; z-index: 0;
  }

  /* HEADER */
  header {
    position: relative; z-index: 10;
    background: #0d0d0d;
    border-bottom: 2px solid var(--red);
    display: flex; align-items: center; justify-content: space-between;
    padding: 0 20px; height: 60px;
    box-shadow: 0 4px 24px rgba(208,2,27,0.3);
  }
  .hamburger { display:flex; flex-direction:column; gap:5px; cursor:pointer; padding:8px; }
  .hamburger span { display:block; width:20px; height:2px; background:#fff; border-radius:2px; }
  .logo {
    font-family: 'Barlow Condensed', sans-serif;
    font-size: 30px; font-weight: 900; letter-spacing: 6px; color: #fff;
    text-shadow: 0 0 20px rgba(255,255,255,0.3);
  }
  .header-right { display:flex; align-items:center; gap:10px; }
  .lang-btn {
    background:transparent; border:1.5px solid rgba(255,255,255,0.3);
    color:#fff; padding:5px 11px; border-radius:6px;
    font-family:'Barlow',sans-serif; font-size:12px; cursor:pointer;
  }
  .bell { font-size:18px; position:relative; cursor:pointer; }
  .bell::after {
    content:''; position:absolute; top:0; right:0;
    width:7px; height:7px; background:var(--red); border-radius:50%;
    border:1.5px solid #111;
  }

  /* MAIN */
  main {
    position:relative; z-index:1;
    display:flex; flex-direction:column; align-items:center;
    padding: 28px 16px 50px;
  }

  /* GAME LOGO */
  .game-title-block { display:flex; flex-direction:column; align-items:center; margin-bottom:20px; gap:4px; }
  .game-logo {
    font-family:'Barlow Condensed',sans-serif;
    font-size:54px; font-weight:900; letter-spacing:4px; line-height:1; color:#fff;
    text-shadow: 0 0 30px rgba(255,50,50,0.8), 0 4px 12px rgba(0,0,0,0.6);
  }
  .game-logo .r { color:#ff2233; }
  .game-logo .w { color:#fff; }
  .game-subtitle {
    font-family:'Barlow Condensed',sans-serif;
    font-size:12px; font-weight:700; letter-spacing:5px;
    color:var(--gold); text-transform:uppercase; opacity:0.8;
  }

  /* SPIN BUTTON */
  .spin-btn-wrap { width:100%; max-width:340px; margin-bottom:28px; }
  .spin-btn {
    width:100%;
    background: linear-gradient(135deg, var(--red-light), var(--red), var(--red-dark));
    border:none; border-radius:50px; padding:17px 40px;
    font-family:'Barlow Condensed',sans-serif;
    font-size:21px; font-weight:900; letter-spacing:4px; color:#fff;
    cursor:pointer; position:relative; overflow:hidden;
    transition: transform .15s, box-shadow .15s;
    box-shadow: 0 8px 30px rgba(208,2,27,.5), 0 2px 0 rgba(255,255,255,.15) inset;
  }
  .spin-btn::before {
    content:''; position:absolute; top:0; left:-100%; width:60%; height:100%;
    background: linear-gradient(90deg,transparent,rgba(255,255,255,.25),transparent);
    transition: left .5s;
  }
  .spin-btn:hover::before { left:150%; }
  .spin-btn:hover { transform:translateY(-2px); box-shadow:0 12px 40px rgba(208,2,27,.65), 0 2px 0 rgba(255,255,255,.15) inset; }
  .spin-btn:active { transform:translateY(1px); }
  .spin-btn:disabled { opacity:.55; cursor:not-allowed; transform:none; }

  /* WHEEL */
  .wheel-wrapper {
    position:relative; width:460px; height:460px;
  }
  .wheel-wrapper::before {
    content:''; position:absolute; inset:-10px; border-radius:50%;
    background: conic-gradient(from 0deg,var(--red) 0%,var(--gold) 10%,var(--red) 20%,var(--gold) 30%,var(--red) 40%,var(--gold) 50%,var(--red) 60%,var(--gold) 70%,var(--red) 80%,var(--gold) 90%,var(--red) 100%);
    filter:blur(6px); opacity:.45;
    animation: glowPulse 3s ease-in-out infinite;
  }
  @keyframes glowPulse {
    0%,100%{opacity:.35;transform:scale(1);}
    50%{opacity:.6;transform:scale(1.02);}
  }
  .wheel-rim {
    position:absolute; inset:0; border-radius:50%;
    background:linear-gradient(145deg,var(--gold-light),var(--gold),#8a6515);
    box-shadow:0 0 0 4px #8a6515,0 0 40px rgba(201,168,76,.4),inset 0 2px 4px rgba(255,255,255,.2);
    z-index:1;
  }
  #wheelCanvas {
    position:absolute; inset:8px; border-radius:50%; z-index:2;
  }
  .wheel-pointer {
    position:absolute; top:-18px; left:50%; transform:translateX(-50%);
    z-index:10; width:30px; height:52px;
    filter:drop-shadow(0 4px 8px rgba(0,0,0,.6));
  }
  .wheel-hub {
    position:absolute; top:50%; left:50%; transform:translate(-50%,-50%);
    z-index:10; width:110px; height:110px; border-radius:50%;
    background: radial-gradient(circle at 35% 35%,#00e600);
    border:4px solid var(--gold);
    box-shadow:0 0 0 2px #8a6515,0 0 30px rgba(0,0,0,.9),0 0 20px rgba(201,168,76,.2),inset 0 2px 4px rgba(255,255,255,.08);
    display:flex; align-items:center; justify-content:center;
  }
  .hub-logo-num {
    font-family:'Barlow Condensed',sans-serif;
    font-size:28px; font-weight:900; color:#fff; letter-spacing:2px;
    text-shadow:0 0 16px rgba(255,255,255,.6),0 2px 4px rgba(0,0,0,.8);
  }

  /* SPINS INFO */
  .spins-info {
    margin-top:22px; display:flex; align-items:center; gap:10px;
    font-size:13px; color:rgba(255,255,255,.45); letter-spacing:1px;
  }
  .spins-dots { display:flex; gap:6px; }
  .spin-dot {
    width:10px; height:10px; border-radius:50%; background:var(--red);
    box-shadow:0 0 6px rgba(208,2,27,.5); transition:all .3s;
  }
  .spin-dot.used { background:rgba(255,255,255,.15); box-shadow:none; }
  .pts-earned {
    font-family:'Barlow Condensed',sans-serif;
    font-size:15px; font-weight:700; color:var(--gold); letter-spacing:1px;
  }

  /* LEGEND */
  .prob-legend {
    margin-top:24px; width:100%; max-width:380px;
    background:rgba(255,255,255,.04);
    border:1px solid rgba(255,255,255,.08);
    border-radius:14px; padding:14px 18px;
    display:flex; flex-direction:column; gap:9px;
  }
  .prob-legend-title {
    font-family:'Barlow Condensed',sans-serif;
    font-size:11px; font-weight:700; letter-spacing:4px;
    color:rgba(255,255,255,.3); text-transform:uppercase; margin-bottom:2px;
  }
  .prob-item { display:flex; align-items:center; gap:9px; }
  .prob-swatch { width:10px; height:10px; border-radius:3px; flex-shrink:0; }
  .prob-label {
    font-family:'Barlow Condensed',sans-serif;
    font-size:13px; font-weight:700; color:rgba(255,255,255,.7); width:44px; flex-shrink:0;
  }
  .prob-pct {
    font-family:'Barlow Condensed',sans-serif;
    font-size:13px; font-weight:700; color:rgba(255,255,255,.45); width:34px; text-align:right; flex-shrink:0;
  }
  .prob-bar-bg { flex:1; height:6px; background:rgba(255,255,255,.08); border-radius:3px; overflow:visible; }
  .prob-bar { height:100%; border-radius:3px; }

  /* HISTORY */
  .history-section { margin-top:24px; width:100%; max-width:380px; }
  .history-title {
    font-family:'Barlow Condensed',sans-serif;
    font-size:11px; font-weight:700; letter-spacing:4px;
    color:rgba(255,255,255,.3); text-transform:uppercase;
    margin-bottom:10px; text-align:center;
  }
  .history-list { display:flex; gap:7px; justify-content:center; flex-wrap:wrap; }
  .history-chip {
    background:rgba(255,255,255,.06); border:1px solid rgba(255,255,255,.1);
    border-radius:50px; padding:4px 13px;
    font-family:'Barlow Condensed',sans-serif; font-size:13px; font-weight:700;
    color:rgba(255,255,255,.5); transition:all .3s;
  }
  .history-chip.new {
    border-color:var(--gold); color:var(--gold-light);
    background:rgba(201,168,76,.1);
    animation:chipIn .4s cubic-bezier(0.34,1.56,0.64,1);
  }
  @keyframes chipIn { from{transform:scale(0);opacity:0;} to{transform:scale(1);opacity:1;} }

  /* RESULT OVERLAY */
  .result-overlay {
    position:fixed; inset:0; background:rgba(0,0,0,.82);
    backdrop-filter:blur(8px); z-index:100;
    display:flex; align-items:center; justify-content:center;
    opacity:0; pointer-events:none; transition:opacity .4s;
  }
  .result-overlay.show { opacity:1; pointer-events:all; }
  .result-card {
    background:linear-gradient(145deg,#1e1e1e,#111);
    border:2px solid var(--gold); border-radius:22px;
    padding:44px 36px; text-align:center; max-width:300px; width:90%;
    box-shadow:0 24px 60px rgba(0,0,0,.7),0 0 40px rgba(201,168,76,.2);
    transform:scale(0.8); transition:transform .4s cubic-bezier(0.34,1.56,0.64,1);
  }
  .result-overlay.show .result-card { transform:scale(1); }
  .result-emoji { font-size:52px; margin-bottom:14px; }
  .result-label {
    font-family:'Barlow Condensed',sans-serif;
    font-size:13px; font-weight:700; letter-spacing:4px; color:var(--gold); margin-bottom:6px;
  }
  .result-value {
    font-family:'Barlow Condensed',sans-serif;
    font-size:60px; font-weight:900; color:#fff; line-height:1;
    text-shadow:0 0 30px rgba(255,255,255,.3); margin-bottom:6px;
  }
  .result-unit {
    font-family:'Barlow Condensed',sans-serif;
    font-size:16px; font-weight:600; color:rgba(255,255,255,.6);
    letter-spacing:2px; margin-bottom:28px;
  }
  .result-close {
    background:linear-gradient(135deg,var(--red-light),var(--red-dark));
    border:none; border-radius:50px; padding:13px 36px;
    font-family:'Barlow Condensed',sans-serif;
    font-size:15px; font-weight:700; letter-spacing:3px; color:#fff;
    cursor:pointer; text-transform:uppercase; width:100%;
    box-shadow:0 6px 20px rgba(208,2,27,.4);
    transition:transform .15s, box-shadow .15s;
  }
  .result-close:hover { transform:translateY(-2px); box-shadow:0 10px 30px rgba(208,2,27,.5); }

  /* CONFETTI */
  #confettiCanvas { position:fixed; inset:0; pointer-events:none; z-index:99; }

  @media (max-width: 500px) {
    .wheel-wrapper { width:92vw; height:92vw; }
    #wheelCanvas { width:calc(92vw - 16px) !important; height:calc(92vw - 16px) !important; }
    .wheel-hub { width:22vw; height:22vw; }
    .hub-logo-num { font-size:5.5vw; }
    .game-logo { font-size:42px; }
  }
</style>
</head>
<body>

<canvas id="confettiCanvas"></canvas>

<header>
  <div class="hamburger"><span></span><span></span><span></span></div>
  <div class="logo">MOTUL</div>
  <div class="header-right">
    <button class="lang-btn">English ▾</button>
    <span class="bell">🔔</span>
  </div>
</header>

<main>
  <div class="game-title-block">
    <div class="game-logo">
      <span class="w">3100</span>
    </div>
    <div class="game-subtitle">SPIN &amp; WIN CHALLENGE</div>
  </div>

  <div class="spin-btn-wrap">
    <button class="spin-btn" id="spinBtn" onclick="spinWheel()">SPIN &amp; WIN</button>
  </div>

  <div class="wheel-wrapper">
    <div class="wheel-rim"></div>
    <canvas id="wheelCanvas" width="444" height="444"></canvas>
    <svg class="wheel-pointer" viewBox="0 0 32 54" fill="none">
      <path d="M16 54 C16 54 0 34 0 20 C0 9 7 0 16 0 C25 0 32 9 32 20 C32 34 16 54 16 54Z" fill="white"/>
      <path d="M16 50 C16 50 3 33 3 20 C3 11 9 3 16 3 C23 3 29 11 29 20 C29 33 16 50 16 50Z" fill="#e0e0e0"/>
      <circle cx="16" cy="20" r="7" fill="#1a1a1a"/>
      <circle cx="16" cy="20" r="4" fill="white" opacity="0.3"/>
    </svg>
    <div class="wheel-hub">
      <div class="hub-logo-num">3100</div>
    </div>
  </div>

  <div class="spins-info">
    <span>SPINS LEFT</span>
    <div class="spins-dots" id="spinsDots">
      <div class="spin-dot"></div>
      <div class="spin-dot"></div>
      <div class="spin-dot"></div>
    </div>
    <span class="pts-earned">+<span id="totalPoints">0</span> pts</span>
  </div>

  <div class="prob-legend">
    <div class="prob-legend-title">Win Odds</div>
    <div class="prob-item">
      <div class="prob-swatch" style="background:#b80016"></div>
      <span class="prob-label">0 pts</span>
      <span class="prob-pct">85%</span>
      <div class="prob-bar-bg"><div class="prob-bar" style="width:85%;background:#b80016"></div></div>
    </div>
    <div class="prob-item">
      <div class="prob-swatch" style="background:#cc44aa"></div>
      <span class="prob-label">5 pts</span>
      <span class="prob-pct">12%</span>
      <div class="prob-bar-bg"><div class="prob-bar" style="width:12%;background:#cc44aa"></div></div>
    </div>
    <div class="prob-item">
      <div class="prob-swatch" style="background:#e87c1e"></div>
      <span class="prob-label">10 pts</span>
      <span class="prob-pct">2%</span>
      <div class="prob-bar-bg"><div class="prob-bar" style="width:2%;background:#e87c1e;min-width:5px"></div></div>
    </div>
    <div class="prob-item">
      <div class="prob-swatch" style="background:#2ecc71;box-shadow:0 0 6px #2ecc71"></div>
      <span class="prob-label" style="color:#2ecc71">45 pts ★</span>
      <span class="prob-pct" style="color:#2ecc71">1%</span>
      <div class="prob-bar-bg"><div class="prob-bar" style="width:1%;background:#2ecc71;min-width:4px;box-shadow:0 0 4px #2ecc71"></div></div>
    </div>
  </div>

  <div class="history-section">
    <div class="history-title">Recent Wins</div>
    <div class="history-list" id="historyList"></div>
  </div>
</main>

<div class="result-overlay" id="resultOverlay">
  <div class="result-card">
    <div class="result-emoji" id="resultEmoji">🎉</div>
    <div class="result-label">YOU WON</div>
    <div class="result-value" id="resultValue">45</div>
    <div class="result-unit" id="resultUnit">POINTS</div>
    <button class="result-close" onclick="closeResult()">COLLECT REWARD</button>
  </div>
</div>

<script>
  // ── SEGMENTS (proportional arcs, total prob = 100) ──────────────────────
  const rawSegments = [
    {label:'0',pts:0, prob:5, color:'#c50018',accent:null},
    {label:'0',pts:0, prob:5, color:'#b80016',accent:null},
    {label:'0',pts:0, prob:5, color:'#c50018',accent:null},
    {label:'0',pts:0, prob:5, color:'#b80016',accent:null},
    {label:'0',pts:0, prob:5, color:'#c50018',accent:null},
    {label:'0',pts:0, prob:5, color:'#b80016',accent:null},
    {label:'5',pts:5, prob:2, color:'#880055',accent:'#cc44aa'},
    {label:'0',pts:0, prob:5, color:'#c50018',accent:null},
    {label:'0',pts:0, prob:5, color:'#b80016',accent:null},
    {label:'0',pts:0, prob:5, color:'#c50018',accent:null},
    {label:'5',pts:5, prob:2, color:'#880055',accent:'#cc44aa'},
    {label:'10',pts:10,prob:1, color:'#7a3d00',accent:'#e87c1e',special:true},
    {label:'0',pts:0, prob:5, color:'#b80016',accent:null},
    {label:'0',pts:0, prob:5, color:'#c50018',accent:null},
    {label:'0',pts:0, prob:5, color:'#b80016',accent:null},
    {label:'5',pts:5, prob:2, color:'#880055',accent:'#cc44aa'},
    {label:'0',pts:0, prob:5, color:'#c50018',accent:null},
    {label:'0',pts:0, prob:5, color:'#b80016',accent:null},
    {label:'5',pts:5, prob:2, color:'#880055',accent:'#cc44aa'},
    {label:'10',pts:10,prob:1, color:'#7a3d00',accent:'#e87c1e',special:true},
    {label:'0',pts:0, prob:5, color:'#c50018',accent:null},
    {label:'0',pts:0, prob:5, color:'#b80016',accent:null},
    {label:'5',pts:5, prob:2, color:'#880055',accent:'#cc44aa'},
    {label:'45',pts:45,prob:1, color:'#0b3d1e',accent:'#2ecc71',special:true,jackpot:true},
    {label:'5',pts:5, prob:2, color:'#880055',accent:'#cc44aa'},
  ];

  const TOTAL_PROB = rawSegments.reduce((s,x)=>s+x.prob,0);
  let cum = 0;
  const segments = rawSegments.map(seg=>{
    const arcFraction = seg.prob / TOTAL_PROB;
    const arcRad = arcFraction * 2 * Math.PI;
    const startFrac = cum / TOTAL_PROB;
    cum += seg.prob;
    return {...seg, arcRad, startFrac, arcFraction};
  });

  let totalPoints = 0;
  let spinsLeft = 3;
  let isSpinning = false;
  let currentAngle = 0;
  let history = [];

  // ── DRAW ────────────────────────────────────────────────────────────────
  function lighten(hex, amt) {
    const n=parseInt(hex.replace('#',''),16);
    const r=Math.min(255,(n>>16)+amt), g=Math.min(255,((n>>8)&0xff)+amt), b=Math.min(255,(n&0xff)+amt);
    return `rgb(${r},${g},${b})`;
  }

  function drawWheel(rot=0) {
    const canvas = document.getElementById('wheelCanvas');
    const ctx = canvas.getContext('2d');
    const cx=canvas.width/2, cy=canvas.height/2, R=cx-2;
    ctx.clearRect(0,0,canvas.width,canvas.height);

    const offset = rot - Math.PI/2;

    for(let i=0;i<segments.length;i++){
      const seg=segments[i];
      const sa = offset + seg.startFrac*2*Math.PI;
      const ea = sa + seg.arcRad;
      const mid = sa + seg.arcRad/2;

      // fill
      const g=ctx.createRadialGradient(cx,cy,R*.15,cx,cy,R);
      g.addColorStop(0,lighten(seg.color,55));
      g.addColorStop(1,seg.color);
      ctx.beginPath(); ctx.moveTo(cx,cy); ctx.arc(cx,cy,R,sa,ea); ctx.closePath();
      ctx.fillStyle=g; ctx.fill();

      // accent band
      if(seg.accent){
        ctx.save();
        ctx.beginPath();
        ctx.arc(cx,cy,R,sa,ea);
        ctx.arc(cx,cy,R*.84,ea,sa,true);
        ctx.closePath();
        ctx.fillStyle=seg.accent;
        ctx.globalAlpha=0.88;
        ctx.fill();
        if(seg.jackpot){
          ctx.beginPath();
          ctx.arc(cx,cy,R,sa,ea);
          ctx.arc(cx,cy,R*.84,ea,sa,true);
          ctx.closePath();
          ctx.shadowColor='#2ecc71'; ctx.shadowBlur=20;
          ctx.fillStyle='rgba(46,204,113,0.35)';
          ctx.fill();
        }
        ctx.restore();
      }

      // divider
      ctx.beginPath(); ctx.moveTo(cx,cy);
      ctx.lineTo(cx+R*Math.cos(sa),cy+R*Math.sin(sa));
      ctx.strokeStyle='rgba(0,0,0,0.28)'; ctx.lineWidth=1; ctx.stroke();

      // label
      if(seg.arcRad>0.045){
        ctx.save();
        ctx.translate(cx,cy); ctx.rotate(mid); ctx.textAlign='right';
        const fs=seg.jackpot?14:seg.special?12:seg.arcRad>0.17?11:10;
        ctx.font=`500 ${fs}px 'Barlow Condensed',sans-serif`;
        ctx.fillStyle=seg.jackpot?'#a8ffcc':seg.accent?'#fff':'rgba(255,255,255,0.78)';
        ctx.shadowColor='rgba(0,0,0,0.7)'; ctx.shadowBlur=4;
        ctx.fillText(seg.label, R*.9, fs*.38);
        if(seg.pts>0){
          ctx.font=`600 ${Math.max(7,fs-3)}px 'Barlow',sans-serif`;
          ctx.fillStyle='rgba(255,255,255,0.5)';
          
        }
        ctx.restore();
      }
    }

    // inner vignette
    const iv=ctx.createRadialGradient(cx,cy,R*.3,cx,cy,R*.5);
    iv.addColorStop(0,'rgba(0,0,0,0)'); iv.addColorStop(1,'rgba(0,0,0,.38)');
    ctx.beginPath(); ctx.arc(cx,cy,R*.5,0,2*Math.PI);
    ctx.fillStyle=iv; ctx.fill();
  }

  // ── SPIN ────────────────────────────────────────────────────────────────
  function spinWheel(){
    if(isSpinning||spinsLeft<=0) return;
    isSpinning=true;
    const btn=document.getElementById('spinBtn');
    btn.disabled=true;

    // pick winner by probability
    let r=Math.random()*100, cumP=0, winIdx=0;
    for(let i=0;i<segments.length;i++){
      cumP+=segments[i].prob;
      if(r<cumP){winIdx=i;break;}
    }

    const seg=segments[winIdx];
    const segMid=(seg.startFrac+seg.arcFraction/2)*2*Math.PI;
    const spins=5+Math.floor(Math.random()*4);
    const target=spins*2*Math.PI+(2*Math.PI-segMid);
    const dur=4500+Math.random()*1500;
    const t0=performance.now(), a0=currentAngle;
    function ease(t){return 1-Math.pow(1-t,4);}

    function frame(now){
      const p=Math.min((now-t0)/dur,1);
      const angle=a0+target*ease(p);
      drawWheel(angle%(2*Math.PI));
      if(p<1){ requestAnimationFrame(frame); return; }
      currentAngle=angle%(2*Math.PI);
      isSpinning=false; spinsLeft--;
      updateDots();
      totalPoints+=seg.pts;
      document.getElementById('totalPoints').textContent=totalPoints;
      setTimeout(()=>showResult(seg),300);
      if(spinsLeft>0) setTimeout(()=>{btn.disabled=false;},2000);
      else { btn.textContent='NO SPINS LEFT'; btn.style.background='rgba(255,255,255,0.1)'; }
    }
    requestAnimationFrame(frame);
  }

  function updateDots(){
    document.querySelectorAll('.spin-dot').forEach((d,i)=>{
      d.classList.toggle('used',i>=(spinsLeft));
    });
  }

  // ── RESULT ──────────────────────────────────────────────────────────────
  function showResult(seg){
    const pts=seg.pts;
    document.getElementById('resultValue').textContent=pts;
    document.getElementById('resultUnit').textContent=pts===0?'BETTER LUCK NEXT TIME':'POINTS';
    document.getElementById('resultEmoji').textContent=pts===0?'😔':pts>=45?'🏆':pts>=10?'🎉':'✨';
    document.getElementById('resultOverlay').classList.add('show');
    if(pts>0) launchConfetti(seg.accent||'#d0021b');
    addHistory(pts);
  }

  function closeResult(){
    document.getElementById('resultOverlay').classList.remove('show');
    stopConfetti();
  }

  function addHistory(pts){
    history.unshift(pts);
    if(history.length>6) history.pop();
    const list=document.getElementById('historyList');
    list.innerHTML='';
    history.forEach((p,i)=>{
      const c=document.createElement('div');
      c.className='history-chip'+(i===0?' new':'');
      c.textContent=p+' pts'; list.appendChild(c);
    });
  }

  // ── CONFETTI ─────────────────────────────────────────────────────────────
  const cc=document.getElementById('confettiCanvas');
  const cctx=cc.getContext('2d');
  let particles=[],confActive=false,confRAF;

  function launchConfetti(color){
    cc.width=window.innerWidth; cc.height=window.innerHeight;
    particles=[]; confActive=true;
    const cols=[color,'#d0021b','#c9a84c','#fff','#f0d080'];
    for(let i=0;i<110;i++) particles.push({
      x:Math.random()*cc.width, y:-20,
      w:5+Math.random()*8, h:4+Math.random()*6,
      color:cols[Math.floor(Math.random()*cols.length)],
      vx:(Math.random()-.5)*6, vy:2+Math.random()*5,
      rot:Math.random()*360, rotV:(Math.random()-.5)*8, opacity:1
    });
    animConf();
  }
  function animConf(){
    if(!confActive) return;
    cctx.clearRect(0,0,cc.width,cc.height);
    particles.forEach(p=>{
      p.x+=p.vx; p.y+=p.vy; p.vy+=0.12; p.rot+=p.rotV;
      if(p.y>cc.height*.85) p.opacity-=0.03;
      if(p.opacity>0){
        cctx.save(); cctx.translate(p.x,p.y); cctx.rotate(p.rot*Math.PI/180);
        cctx.globalAlpha=Math.max(0,p.opacity); cctx.fillStyle=p.color;
        cctx.fillRect(-p.w/2,-p.h/2,p.w,p.h); cctx.restore();
      }
    });
    particles=particles.filter(p=>p.opacity>0);
    if(particles.length>0) confRAF=requestAnimationFrame(animConf);
    else cctx.clearRect(0,0,cc.width,cc.height);
  }
  function stopConfetti(){
    confActive=false; cancelAnimationFrame(confRAF);
    cctx.clearRect(0,0,cc.width,cc.height);
  }

  // ── INIT ─────────────────────────────────────────────────────────────────
  drawWheel(0);
</script>
</body>
</html>
"""

components.html(WHEEL_HTML, height=1000, scrolling=False)
