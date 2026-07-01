DASHBOARD_HTML = """<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="UTF-8"/>
<meta name="viewport" content="width=device-width, initial-scale=1.0"/>
<title>Clinic AI</title>
<style>
:root {
  --bg: #0f1117; --card: #1a1d27; --border: #2d3148;
  --accent: #6c63ff; --accent2: #4ade80; --danger: #f87171;
  --text: #e2e8f0; --muted: #64748b; --radius: 12px;
}
* { box-sizing: border-box; margin: 0; padding: 0; }
body { background: var(--bg); color: var(--text); font-family: 'Segoe UI', system-ui, sans-serif; min-height: 100vh; }

/* Header */
header { background: var(--card); padding: 1rem 2rem; display: flex; align-items: center; gap: .8rem; border-bottom: 1px solid var(--border); }
header .logo { font-size: 1.6rem; }
header h1 { font-size: 1.2rem; font-weight: 700; }
.badge { background: var(--accent2); color: #000; border-radius: 999px; padding: .15rem .6rem; font-size: .65rem; font-weight: 700; letter-spacing: .05em; }

/* Layout */
main { padding: 2rem; max-width: 1100px; margin: 0 auto; display: grid; gap: 1.5rem; }

/* Stat cards */
.stats { display: grid; grid-template-columns: repeat(auto-fit, minmax(200px, 1fr)); gap: 1rem; }
.stat-card { background: var(--card); border: 1px solid var(--border); border-radius: var(--radius); padding: 1.25rem 1.5rem; }
.stat-card .label { font-size: .75rem; text-transform: uppercase; letter-spacing: .06em; color: var(--muted); margin-bottom: .5rem; }
.stat-card .value { font-size: 2.2rem; font-weight: 800; }
.stat-card .sub { font-size: .78rem; color: var(--muted); margin-top: .3rem; }

/* Card */
.card { background: var(--card); border: 1px solid var(--border); border-radius: var(--radius); padding: 1.5rem; }
.card-title { font-size: .75rem; text-transform: uppercase; letter-spacing: .06em; color: var(--muted); margin-bottom: 1rem; }

/* Voice panel */
.voice-panel { display: flex; flex-direction: column; gap: 1rem; }
.voice-controls { display: flex; align-items: center; gap: 1rem; flex-wrap: wrap; }
.btn { border: none; border-radius: 8px; padding: .7rem 1.4rem; font-size: .9rem; font-weight: 600; cursor: pointer; transition: all .2s; }
.btn-primary { background: var(--accent); color: #fff; }
.btn-primary:hover { opacity: .85; }
.btn-primary.recording { background: var(--danger); animation: pulse 1.2s infinite; }
@keyframes pulse { 0%,100%{opacity:1} 50%{opacity:.55} }
.btn-secondary { background: var(--border); color: var(--text); }
.btn-secondary:hover { background: #3a3f5c; }

.waveform { height: 40px; display: flex; align-items: center; gap: 3px; opacity: 0; transition: opacity .3s; }
.waveform.active { opacity: 1; }
.waveform span { display: inline-block; width: 3px; background: var(--accent); border-radius: 2px; animation: wave 1s ease-in-out infinite; }
.waveform span:nth-child(2){animation-delay:.1s} .waveform span:nth-child(3){animation-delay:.2s}
.waveform span:nth-child(4){animation-delay:.3s} .waveform span:nth-child(5){animation-delay:.4s}
@keyframes wave { 0%,100%{height:8px} 50%{height:32px} }

.transcript-box { background: #12151f; border: 1px solid var(--border); border-radius: 8px; padding: 1rem; min-height: 48px; font-size: .88rem; color: var(--muted); font-style: italic; }
.transcript-box.has-text { color: var(--text); font-style: normal; }
.response-box { background: #12151f; border: 1px solid var(--accent); border-radius: 8px; padding: 1rem; min-height: 48px; font-size: .9rem; line-height: 1.5; }

/* Status pill */
.status-pill { display: inline-flex; align-items: center; gap: .4rem; font-size: .8rem; }
.dot { width: 8px; height: 8px; border-radius: 50%; background: var(--accent2); }
.dot.busy { background: var(--danger); animation: pulse 1s infinite; }
.dot.idle { background: var(--muted); }

/* Table */
table { width: 100%; border-collapse: collapse; font-size: .85rem; }
thead th { padding: .6rem .8rem; text-align: left; color: var(--muted); font-size: .72rem; text-transform: uppercase; letter-spacing: .05em; border-bottom: 1px solid var(--border); }
tbody td { padding: .65rem .8rem; border-bottom: 1px solid #1a1f35; }
tbody tr:hover td { background: #1e2235; }
.status-scheduled { color: var(--accent2); font-weight: 600; }
.status-cancelled  { color: var(--danger); }
.status-completed  { color: #60a5fa; }

/* Book form */
.form-grid { display: grid; grid-template-columns: 1fr 1fr; gap: .8rem; }
.form-group { display: flex; flex-direction: column; gap: .35rem; }
.form-group label { font-size: .75rem; color: var(--muted); }
.form-group input { background: #12151f; border: 1px solid var(--border); border-radius: 6px; color: var(--text); padding: .5rem .75rem; font-size: .88rem; }
.form-group input:focus { outline: none; border-color: var(--accent); }
.form-group.full { grid-column: 1 / -1; }

/* Tabs */
.tabs { display: flex; gap: .5rem; margin-bottom: 1.2rem; }
.tab { background: transparent; border: 1px solid var(--border); border-radius: 6px; color: var(--muted); padding: .4rem .9rem; font-size: .82rem; cursor: pointer; transition: all .2s; }
.tab.active { background: var(--accent); border-color: var(--accent); color: #fff; }
.tab-panel { display: none; }
.tab-panel.active { display: block; }

/* Toast */
#toast { position: fixed; bottom: 1.5rem; right: 1.5rem; background: var(--accent); color: #fff; padding: .75rem 1.25rem; border-radius: 8px; font-size: .88rem; opacity: 0; transition: opacity .3s; pointer-events: none; z-index: 999; }
#toast.show { opacity: 1; }
</style>
</head>
<body>
<header>
  <div class="logo">🏥</div>
  <h1>Clinic AI</h1>
  <span class="badge">LOCAL</span>
  <div style="margin-left:auto" id="system-status">
    <span class="status-pill"><span class="dot" id="status-dot"></span><span id="status-text">Initialising…</span></span>
  </div>
</header>

<main>

  <!-- Stats -->
  <div class="stats">
    <div class="stat-card">
      <div class="label">Today's Appointments</div>
      <div class="value" id="stat-today">—</div>
      <div class="sub" id="stat-today-sub">loading…</div>
    </div>
    <div class="stat-card">
      <div class="label">Upcoming (next 7 days)</div>
      <div class="value" id="stat-week">—</div>
      <div class="sub">scheduled</div>
    </div>
    <div class="stat-card">
      <div class="label">Voice Sessions Today</div>
      <div class="value" id="stat-voice">—</div>
      <div class="sub">interactions logged</div>
    </div>
  </div>

  <!-- Voice Assistant -->
  <div class="card">
    <div class="card-title">🎙 Voice Assistant</div>
    <div class="voice-panel">
      <div class="voice-controls">
        <button class="btn btn-primary" id="recordBtn" onclick="toggleRecord()">🎙 Start Recording</button>
        <div class="waveform" id="waveform">
          <span></span><span></span><span></span><span></span><span></span>
        </div>
      </div>
      <div class="transcript-box" id="transcript-box">Transcript will appear here after recording…</div>
      <div class="response-box" id="response-box" style="color:var(--muted)">AI response will appear here…</div>
    </div>
  </div>

  <!-- Main panel with tabs -->
  <div class="card">
    <div class="tabs">
      <button class="tab active" onclick="switchTab('schedule')">📅 Today's Schedule</button>
      <button class="tab" onclick="switchTab('book')">➕ Book Appointment</button>
      <button class="tab" onclick="switchTab('all')">📋 All Appointments</button>
    </div>

    <!-- Schedule tab -->
    <div class="tab-panel active" id="tab-schedule">
      <table>
        <thead><tr><th>Time</th><th>Patient</th><th>Doctor</th><th>Status</th><th>Notes</th><th>Action</th></tr></thead>
        <tbody id="today-appts"><tr><td colspan="6" style="color:var(--muted);text-align:center;padding:1.5rem">Loading…</td></tr></tbody>
      </table>
    </div>

    <!-- Book tab -->
    <div class="tab-panel" id="tab-book">
      <div class="form-grid">
        <div class="form-group">
          <label>Patient Name *</label>
          <input id="f-name" type="text" placeholder="e.g. Ramesh Patil"/>
        </div>
        <div class="form-group">
          <label>Phone</label>
          <input id="f-phone" type="text" placeholder="9876543210"/>
        </div>
        <div class="form-group">
          <label>Doctor *</label>
          <input id="f-doctor" type="text" placeholder="e.g. Dr. Sharma"/>
        </div>
        <div class="form-group">
          <label>Date *</label>
          <input id="f-date" type="date"/>
        </div>
        <div class="form-group">
          <label>Time *</label>
          <input id="f-time" type="time"/>
        </div>
        <div class="form-group">
          <label>Notes</label>
          <input id="f-notes" type="text" placeholder="Optional notes"/>
        </div>
        <div class="form-group full" style="margin-top:.5rem">
          <button class="btn btn-primary" onclick="bookAppointment()">✓ Confirm Appointment</button>
        </div>
      </div>
    </div>

    <!-- All appointments tab -->
    <div class="tab-panel" id="tab-all">
      <table>
        <thead><tr><th>Date</th><th>Time</th><th>Patient ID</th><th>Doctor</th><th>Status</th><th>Notes</th></tr></thead>
        <tbody id="all-appts"><tr><td colspan="6" style="color:var(--muted);text-align:center;padding:1.5rem">Click to load…</td></tr></tbody>
      </table>
    </div>
  </div>

</main>

<div id="toast"></div>

<script>
// ── Globals ──────────────────────────────────────────────────────────────────
let mediaRecorder, chunks = [], recording = false;
const today = new Date().toISOString().split('T')[0];

// Pre-fill date field
document.getElementById('f-date').value = today;

// ── Status ───────────────────────────────────────────────────────────────────
async function checkStatus() {
  try {
    await fetch('/api/appointments/?date=' + today);
    setStatus('Ready', 'idle');
  } catch(e) {
    setStatus('Offline', 'busy');
  }
}

function setStatus(text, state) {
  document.getElementById('status-text').textContent = text;
  const dot = document.getElementById('status-dot');
  dot.className = 'dot ' + state;
}

// ── Voice ────────────────────────────────────────────────────────────────────
async function toggleRecord() {
  const btn = document.getElementById('recordBtn');
  const wave = document.getElementById('waveform');

  if (!recording) {
    try {
      const stream = await navigator.mediaDevices.getUserMedia({ audio: true });
      mediaRecorder = new MediaRecorder(stream);
      chunks = [];
      mediaRecorder.ondataavailable = e => chunks.push(e.data);
      mediaRecorder.onstop = sendAudio;
      mediaRecorder.start();
      recording = true;
      btn.classList.add('recording');
      btn.textContent = '⏹ Stop Recording';
      wave.classList.add('active');
      setStatus('Recording…', 'busy');
    } catch(e) {
      showToast('Microphone access denied.', true);
    }
  } else {
    mediaRecorder.stop();
    mediaRecorder.stream.getTracks().forEach(t => t.stop());
    recording = false;
    btn.classList.remove('recording');
    btn.textContent = '🎙 Start Recording';
    wave.classList.remove('active');
    setStatus('Processing…', 'busy');
  }
}

async function sendAudio() {
  const blob = new Blob(chunks, { type: 'audio/webm' });
  const fd = new FormData();
  fd.append('audio', blob, 'recording.webm');

  const tbox = document.getElementById('transcript-box');
  const rbox = document.getElementById('response-box');
  tbox.textContent = 'Transcribing…';
  tbox.classList.remove('has-text');
  rbox.textContent = 'Waiting for AI response…';
  rbox.style.color = 'var(--muted)';

  try {
    const resp = await fetch('/api/voice/process', { method: 'POST', body: fd });
    if (resp.ok) {
      const transcript = resp.headers.get('X-Transcript') || '(transcript unavailable)';
      tbox.textContent = transcript;
      tbox.classList.add('has-text');

      const audioBlob = await resp.blob();
      const audio = new Audio(URL.createObjectURL(audioBlob));
      audio.play();
      rbox.textContent = '▶ Playing spoken response…';
      rbox.style.color = 'var(--text)';
      audio.onended = () => { rbox.textContent = 'Response played. Ready for next input.'; };
      showToast('Appointment processed!');
      loadTodayAppointments();
    } else {
      const err = await resp.text();
      rbox.textContent = 'Error: ' + err;
      rbox.style.color = 'var(--danger)';
    }
  } catch(e) {
    rbox.textContent = 'Network error — is the server running?';
    rbox.style.color = 'var(--danger)';
  }
  setStatus('Ready', 'idle');
}

// ── Appointments ──────────────────────────────────────────────────────────────
async function loadTodayAppointments() {
  const resp = await fetch('/api/appointments/?date=' + today);
  const data = await resp.json();

  document.getElementById('stat-today').textContent = data.length;
  document.getElementById('stat-today-sub').textContent =
    data.length === 1 ? '1 appointment' : data.length + ' appointments';

  const tbody = document.getElementById('today-appts');
  if (!data.length) {
    tbody.innerHTML = '<tr><td colspan="6" style="color:var(--muted);text-align:center;padding:1.5rem">No appointments today.</td></tr>';
    return;
  }
  tbody.innerHTML = data.map(a => `
    <tr>
      <td><strong>${a.time}</strong></td>
      <td>Patient #${a.patient_id}</td>
      <td>${a.doctor}</td>
      <td><span class="status-${a.status}">${a.status}</span></td>
      <td style="color:var(--muted)">${a.notes || '—'}</td>
      <td>
        ${a.status === 'scheduled' ? `<button class="btn btn-secondary" style="padding:.3rem .7rem;font-size:.75rem" onclick="cancelAppt(${a.id})">Cancel</button>` : ''}
      </td>
    </tr>`).join('');
}

async function loadAllAppointments() {
  const resp = await fetch('/api/appointments/');
  const data = await resp.json();
  document.getElementById('stat-week').textContent = data.length;
  const tbody = document.getElementById('all-appts');
  if (!data.length) {
    tbody.innerHTML = '<tr><td colspan="6" style="color:var(--muted);text-align:center;padding:1.5rem">No scheduled appointments.</td></tr>';
    return;
  }
  tbody.innerHTML = data.map(a => `
    <tr>
      <td>${a.date}</td>
      <td>${a.time}</td>
      <td>#${a.patient_id}</td>
      <td>${a.doctor}</td>
      <td><span class="status-${a.status}">${a.status}</span></td>
      <td style="color:var(--muted)">${a.notes || '—'}</td>
    </tr>`).join('');
}

async function cancelAppt(id) {
  if (!confirm('Cancel appointment #' + id + '?')) return;
  await fetch('/api/appointments/' + id, { method: 'DELETE' });
  showToast('Appointment cancelled.');
  loadTodayAppointments();
}

async function bookAppointment() {
  const name   = document.getElementById('f-name').value.trim();
  const phone  = document.getElementById('f-phone').value.trim();
  const doctor = document.getElementById('f-doctor').value.trim();
  const date   = document.getElementById('f-date').value;
  const time   = document.getElementById('f-time').value;
  const notes  = document.getElementById('f-notes').value.trim();

  if (!name || !doctor || !date || !time) {
    showToast('Please fill in name, doctor, date and time.', true);
    return;
  }

  const resp = await fetch('/api/appointments/', {
    method: 'POST',
    headers: { 'Content-Type': 'application/json' },
    body: JSON.stringify({ patient_name: name, phone, doctor, date, time, notes }),
  });
  const result = await resp.json();
  showToast('Appointment #' + result.appointment_id + ' booked!');
  loadTodayAppointments();
  switchTab('schedule');
}

// ── Tabs ─────────────────────────────────────────────────────────────────────
function switchTab(name) {
  document.querySelectorAll('.tab, .tab-panel').forEach(el => el.classList.remove('active'));
  document.getElementById('tab-' + name).classList.add('active');
  event.target.classList.add('active');
  if (name === 'all') loadAllAppointments();
}

// ── Toast ────────────────────────────────────────────────────────────────────
function showToast(msg, error = false) {
  const t = document.getElementById('toast');
  t.textContent = msg;
  t.style.background = error ? 'var(--danger)' : 'var(--accent)';
  t.classList.add('show');
  setTimeout(() => t.classList.remove('show'), 3000);
}

// ── Init ─────────────────────────────────────────────────────────────────────
checkStatus();
loadTodayAppointments();
</script>
</body>
</html>"""
