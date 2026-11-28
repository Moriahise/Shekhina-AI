<script setup>
import { gatewayOrigin } from '../../lib/config.js';

export default {
  data: { status: 'Testcode eingeben. Dann sprechen.', reference: '', busy: false },
  enterCode(event) { this.token = event.detail.value; },
  stop() {
    this.generation = (this.generation || 0) + 1;
    if (this.recognition) {
      this.recognition.abort();
      this.recognition = null;
    }
    if (this.player) {
      this.player.destroy();
      this.player = null;
    }
    this.setData({ busy: false, status: 'Gestoppt.', reference: '' });
  },
  onHide() { this.stop(); this.token = ''; },
  onUnload() { this.stop(); this.token = ''; },
  listen() {
    if (this.data.busy) return;
    if (!/^https:\/\/[a-z0-9.-]+(:[0-9]+)?$/i.test(gatewayOrigin) || !this.token) {
      this.setData({ status: 'HTTPS-Ziel und Testcode erforderlich.' });
      return;
    }
    const generation = this.generation || 0;
    this.generation = generation;
    const active = () => this.generation === generation;
    try {
      const recognition = new SpeechRecognition();
      recognition.lang = 'de-DE';
      recognition.interimResults = false;
      this.recognition = recognition;
      this.setData({ busy: true, reference: '', status: 'Sprich: Beginne Daf Yomi.' });
      recognition.onresult = event => {
        if (!active() || !this.recognition) return;
        const result = event.results[event.resultIndex || 0];
        if (!result.isFinal) return;
        this.recognition = null;
        recognition.stop();
        this.ask(result[0].transcript, generation);
      };
      recognition.onend = () => {
        if (active() && this.recognition === recognition) {
          this.recognition = null;
          this.setData({ busy: false, status: 'Keine Sprache erkannt.' });
        }
      };
      recognition.onerror = () => {
        if (!active() || this.recognition !== recognition) return;
        this.recognition = null;
        this.setData({ busy: false, status: 'Spracheingabe nicht verfügbar.' });
      };
      recognition.start();
    } catch (_) {
      this.recognition = null;
      this.setData({ busy: false, status: 'Spracheingabe nicht verfügbar.' });
    }
  },
  async ask(question, generation) {
    this.setData({ status: 'Tages-Daf wird geladen.' });
    try {
      const response = await fetch(gatewayOrigin + '/v1/ask', {
        method: 'POST', redirect: 'error',
        headers: { 'Content-Type': 'application/json', Authorization: 'Bearer ' + this.token },
        body: JSON.stringify({ question, allowed_sources: ['daf-yomi'] })
      });
      if (generation !== this.generation) return;
      if (!response.ok) {
        const messages = { 401: 'Testcode abgelaufen.', 404: 'Kein Lernblatt.', 422: 'Befehl nicht erkannt.' };
        this.setData({ busy: false, status: messages[response.status] || 'Gateway nicht verfügbar.' });
        return;
      }
      const reply = await response.json();
      if (generation !== this.generation) return;
      this.setData({ status: reply.answer, reference: reply.reference });
      this.playProbe(gatewayOrigin + '/audio/ohev.ogg', generation);
    } catch (_) {
      if (generation === this.generation) this.setData({ busy: false, status: 'Verbindung prüfen.' });
    }
  },
  localProbe() {
    if (this.data.busy) return;
    this.generation = this.generation || 0;
    this.setData({ busy: true, status: 'Hebräische Audioprobe', reference: 'אוֹהֵב' });
    this.playProbe('/assets/ohev.ogg', this.generation);
  },
  playProbe(src, generation) {
    const finish = failed => {
      if (generation !== this.generation) return;
      if (this.player) this.player.destroy();
      this.player = null;
      this.setData(failed ? {busy:false, status:'Audio nicht verfügbar.'} : {busy:false});
    };
    try {
      const player = new AudioPlayer();
      this.player = player;
      player.onCanplay(() => { if (generation === this.generation) player.play(); });
      player.onEnded(() => finish(false));
      player.onError(() => finish(true));
      player.src = src;
    } catch (_) { finish(true); }
  }
};
</script>
<page>
  <view class="panel">
    <text>{{ status }}</text>
    <text>{{ reference }}</text>
    <input placeholder="Testcode" maxLength="64" bindinput="enterCode" />
    <view class="actions">
      <button bindtap="listen">Sprechen</button>
      <button bindtap="localProbe">Audioprobe</button>
      <button bindtap="stop">Stopp</button>
    </view>
  </view>
</page>
<style>
.panel { display:flex; flex-direction:column; padding:8px; color:#40ff5e; font-size:20px; }
.actions { display:flex; flex-direction:row; }
button { font-size:18px; margin:2px; }
</style>
