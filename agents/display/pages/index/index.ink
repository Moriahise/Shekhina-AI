<script setup>
const cards = [
  { language: 'Deutsch', sample: 'Die Anzeige ist bereit.' },
  { language: 'English', sample: 'The display is ready.' },
  { language: 'עברית', sample: 'שָׁלוֹם עוֹלָם' },
  { language: 'ארמית', sample: 'תָּא שְׁמַע' },
  { language: 'HE / EN', sample: 'ברכות', tail: '2a · Berakhot', hint: 'Click · Audioprobe starten' },
  { language: 'Audioprobe', sample: 'אוֹהֵב', audio: '/assets/ohev.ogg' }
];

export default {
  data: { index: 0, language: cards[0].language, sample: cards[0].sample, tail: '', hint: 'Click · Weiter', audioStatus: '' },
  openPilot() { wx.navigateTo({ url: '/pages/pilot/index' }); },
  releaseAudio() {
    const player = this.player;
    this.player = null;
    if (player) player.destroy();
  },
  onHide() { this.releaseAudio(); },
  onUnload() { this.releaseAudio(); },
  startAudio(src) {
    this.setData({ audioStatus: 'Audio wird geladen …' });
    try {
      const player = new AudioPlayer();
      this.player = player;
      const finish = status => {
        if (this.player !== player) return;
        this.releaseAudio();
        this.setData({ audioStatus: status });
      };
      player.onPlay(() => {
        if (this.player === player) this.setData({ audioStatus: 'Wiedergabe läuft' });
      });
      player.onEnded(() => finish('Wiedergabe beendet'));
      player.onError(() => finish('Audio nicht verfügbar'));
      player.autoplay = true;
      player.src = src;
    } catch (_) {
      this.releaseAudio();
      this.setData({ audioStatus: 'Audio nicht verfügbar' });
    }
  },
  nextCard() {
    const index = (this.data.index + 1) % cards.length;
    const card = cards[index];
    this.releaseAudio();
    this.setData({ index, language: card.language, sample: card.sample, tail: card.tail || '',
      hint: card.hint || 'Click · Weiter', audioStatus: '' });
    if (card.audio) this.startAudio(card.audio);
  },
  onKeyUp(event) {
    if (event.code === 'Enter') this.nextCard();
    if (event.code === 'ArrowDown') this.openPilot();
  }
};
</script>

<page>
  <view class="screen">
    <text class="language">{{ language }}</text>
    <view class="mixed"><text>{{ sample }}</text><text>{{ tail }}</text></view>
    <text wx:if="{{audioStatus}}" class="next">{{ audioStatus }}</text>
    <text class="next">{{ hint }} · Swipe backward · Gerätetest</text>
  </view>
</page>

<style>
.screen { display: flex; flex-direction: column; align-items: center; justify-content: center; height: 100%; }
.language { color: #40ff5e; font-size: 20px; }
.mixed { display:flex; flex-direction:row; font-size:30px; color:#40ff5e; margin-top:10px; }
.mixed text { margin:0 4px; }
.next { color: #40ff5e; font-size: 17px; margin-top: 16px; }
</style>
