// frontend/main.js (very simplified)
const ws = new WebSocket("ws://localhost:8000/ws");
ws.onmessage = (ev)=> {
  const msg = JSON.parse(ev.data);
  if(msg.type === 'avatar_ready'){
    document.querySelector('#avatar').src = 'data:image/png;base64,' + msg.avatar_b64;
  }
};
