<script setup>
import { gatewayOrigin } from '../../lib/config.js';

const actions = ['Koppeln', 'Sprechen', 'Audioprobe', 'Stopp'];

export default {
  data: { status: 'Bereit.', reference: '', busy: false, selected: 0,
    action: 'Koppeln', position: '1 / 4', pairCode: '' },
  select(index) {
    const action = index === 0 && this.data.pairCode ? 'Kopplung prüfen' : actions[index];
    this.setData({ selected: index, action, position: (index + 1) + ' / 4' });
  },
  onKeyUp(event) {
    const key = event.code;
    if (key === 'ArrowUp' || key === 'ArrowDown') {
      this.select((this.data.selected + (key === 'ArrowDown' ? 1 : 3)) % actions.length);
    } else if (key === 'Enter') {
      if (this.data.selected === 0) return this.pair();
      if (this.data.selected === 1) return this.listen();
      if (this.data.selected === 2) return this.localProbe();
      return this.stop();
    }
  },
  async pair() {
    if (this.data.busy) return;
    if (!/^https:\/\/[a-z0-9.-]+(:[0-9]+)?$/i.test(gatewayOrigin)) {
      this.setData({status: 'HTTPS-Ziel fehlt.'});
      return;
    }
    const checking = Boolean(this.data.pairCode);
    const generation = (this.generation || 0) + 1;
    this.generation = generation;
    this.setData({busy: true, status: 'Gateway wird kontaktiert.', reference: ''});
    try {
      const response = await fetch(gatewayOrigin + (checking ? '/v1/pair/check' : '/v1/pair/start'), {
        method: 'POST', redirect: 'error',
        headers: checking ? {Authorization: 'Bearer ' + this.pendingKey} : {}
      });
      if (generation !== this.generation) return;
      if (checking && response.status === 409) {
        this.setData({status: 'Zuerst am PC freigeben.'});
        return;
      }
      if (!response.ok) {
        if (response.status === 401) {
          this.pendingKey = '';
          this.setData({pairCode: '', status: checking ? 'Code abgelaufen. Erneut koppeln.' : 'Pilot am PC neu starten.'});
          this.select(0);
        } else {
          this.setData({status: response.status === 404 ? 'Kopplungsdienst am PC fehlt.' : 'Gateway nicht bereit.'});
        }
        return;
      }
      if (checking) {
        this.token = this.pendingKey;
        this.pendingKey = '';
        this.setData({pairCode: '', status: 'Mit dem PC gekoppelt.'});
        this.select(1);
      } else {
        const ticket = await response.json();
        if (generation !== this.generation) return;
        this.pendingKey = ticket.device_key;
        this.setData({pairCode: ticket.code, status: 'Code am PC freigeben.'});
        this.select(0);
      }
    } catch (_) {
      if (generation === this.generation) this.setData({status: 'Verbindung zum PC prüfen.'});
    } finally {
      if (generation === this.generation) this.setData({busy: false});
    }
  },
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
  leave() {
    this.stop();
    this.token = '';
    this.pendingKey = '';
    this.setData({pairCode: '', status: 'Bereit.'});
    this.select(0);
  },
  onHide() { this.leave(); },
  onUnload() { this.leave(); },
  listen() {
    if (this.data.busy) return;
    if (!/^https:\/\/[a-z0-9.-]+(:[0-9]+)?$/i.test(gatewayOrigin) || !this.token) {
      this.setData({ status: 'HTTPS-Ziel prüfen und zuerst koppeln.' });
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
      this.setData({ busy: true, reference: '', status: 'Sprich: Heute lernen.' });
      recognition.onresult = event => {
        if (!active() || !this.recognition) return;
        const result = event.results[event.resultIndex || 0];
        if (!result.isFinal) return;
        this.recognition = null;
        recognition.stop();
        const spoken = (result[0].transcript || '').trim();
        if (!spoken) {
          this.setData({busy: false, status: 'Keine Sprache erkannt.'});
          return;
        }
        this.ask(spoken, generation);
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
        const messages = { 401: 'Sitzung abgelaufen. Erneut koppeln.', 404: 'Kein Lernblatt.', 422: 'Befehl nicht erkannt.' };
        this.setData({ busy: false, status: messages[response.status] || 'Gateway nicht verfügbar.',
          reference: response.status === 422 ? 'Gehört: ' + question : '' });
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
    let current;
    const finish = failed => {
      if (generation !== this.generation) return;
      const player = this.player;
      if (!player || player !== current) return;
      this.player = null;
      player.destroy();
      this.setData(failed ? {busy:false, status:'Audio nicht verfügbar.'} : {busy:false});
    };
    try {
      const player = new AudioPlayer();
      this.player = player;
      current = player;
      player.autoplay = true;
      player.onEnded(() => finish(false));
      player.onError(() => finish(true));
      player.src = src;
    } catch (_) {
      if (this.player) finish(true);
      else this.setData({busy: false, status: 'Audio nicht verfügbar.'});
    }
  }
};
</script>
<page>
  <view class="panel">
    <text class="hint">{{ position }} · Gerätetest</text>
    <text class="action">{{ action }}</text>
    <text>{{ status }}</text>
    <text wx:if="{{pairCode}}" class="action">{{ pairCode }}</text>
    <text wx:if="{{reference}}">{{ reference }}</text>
    <text class="hint">Wischen · Auswahl</text>
    <text class="hint">Einmal tippen · Ausführen</text>
  </view>
</page>
<style>
.panel { display:flex; flex-direction:column; align-items:center; justify-content:center; height:100%; color:#40ff5e; font-size:21px; }
.action { font-size:30px; margin:4px; }
.hint { font-size:17px; margin:3px; }
</style>
