<script setup>
const cards = [
  { language: 'Deutsch', sample: 'Die Anzeige ist bereit.' },
  { language: 'English', sample: 'The display is ready.' },
  { language: 'עברית', sample: 'שָׁלוֹם עוֹלָם' },
  { language: 'ארמית', sample: 'תָּא שְׁמַע' },
  { language: 'HE / EN', sample: 'ברכות', tail: '2a · Berakhot' }
];

export default {
  data: { index: 0, language: cards[0].language, sample: cards[0].sample, tail: '' },
  openPilot() { wx.navigateTo({ url: '/pages/pilot/index' }); },
  nextCard() {
    const index = (this.data.index + 1) % cards.length;
    this.setData({ index, language: cards[index].language, sample: cards[index].sample, tail: cards[index].tail || '' });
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
    <text class="next">Enter · Weiter     ↓ · Gerätetest</text>
  </view>
</page>

<style>
.screen { display: flex; flex-direction: column; align-items: center; justify-content: center; height: 100%; }
.language { color: #40ff5e; font-size: 20px; }
.mixed { display:flex; flex-direction:row; font-size:30px; color:#40ff5e; margin-top:10px; }
.mixed text { margin:0 4px; }
.next { color: #40ff5e; font-size: 17px; margin-top: 16px; }
</style>
