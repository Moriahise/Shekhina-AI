const { test } = require('node:test');
const assert = require('node:assert/strict');
const fs = require('node:fs');
const vm = require('node:vm');

function page(globals = {}) {
  const directory = 'agents/display/';
  const config = JSON.parse(fs.readFileSync(directory + 'app.json', 'utf8'));
  assert.deepEqual(config.permissions, ['INTERNET','RECORD_AUDIO']);
  const ink = fs.readFileSync(directory + config.pages[0] + '.ink', 'utf8');
  const script = ink.match(/<script setup>([\s\S]+?)<\/script>/)[1];
  const options = vm.runInNewContext(script.replace('export default', 'const page =') + '\npage', globals);
  options.setData = function (patch) { Object.assign(this.data, patch); };
  return options;
}

test('One Enter per card, including vowels, mixed direction and wraparound', () => {
  const screen = page();
  const samples = ['Die Anzeige ist bereit.', 'The display is ready.', 'שָׁלוֹם עוֹלָם',
    'תָּא שְׁמַע', 'ברכות 2a · Berakhot', 'אוֹהֵב', 'Die Anzeige ist bereit.'];
  for (const sample of samples) {
    assert.equal([screen.data.sample, screen.data.tail].filter(Boolean).join(' '), sample);
    screen.onKeyUp({ code: 'Enter' });
  }
});

test('A click after the mixed card starts the bundled audio and leaving ignores late events', () => {
  let player;
  const screen = page({AudioPlayer: class {
    constructor() { player = this; }
    onPlay(fn) { this.playing = fn; }
    onEnded(fn) { this.ended = fn; }
    onError(fn) { this.failed = fn; }
    destroy() { this.destroyed = true; }
  }});
  for (let i = 0; i < 5; i++) screen.onKeyUp({code: 'Enter'});
  assert.equal(player.src, '/assets/ohev.ogg');
  assert.equal(player.autoplay, true);
  player.playing();
  assert.equal(screen.data.audioStatus, 'Wiedergabe läuft');
  player.ended();
  assert.equal(screen.data.audioStatus, 'Wiedergabe beendet');
  assert.equal(player.destroyed, true);
  screen.onKeyUp({code: 'Enter'});
  player.failed();
  assert.equal(screen.data.audioStatus, '');
});

test('Other key releases leave the active card in place', () => {
  const screen = page();
  screen.onKeyUp({ code: 'Escape' });
  assert.equal(screen.data.index, 0);
});

function pilot(overrides = {}) {
  const ink = fs.readFileSync('agents/display/pages/pilot/index.ink', 'utf8');
  const script = ink.match(/<script setup>([\s\S]+?)<\/script>/)[1]
    .replace(/import .*?;/, '').replace('export default', 'const page =');
  const options = vm.runInNewContext(script + '\npage', {gatewayOrigin: '', ...overrides});
  options.setData = function(patch) { Object.assign(this.data, patch); };
  return options;
}

test('Unconfigured device makes no microphone or network request', () => {
  const screen = pilot();
  screen.listen();
  assert.equal(screen.data.busy, false);
  assert.match(screen.data.status, /HTTPS/);
});

test('A stopped request cannot play a late audio response', async () => {
  let deliver;
  const screen = pilot({fetch: () => new Promise(resolve => { deliver = resolve; })});
  screen.generation = 0;
  const request = screen.ask('Beginne Daf Yomi', 0);
  screen.stop();
  deliver({ok:true, json: async () => ({answer:'late'})});
  await request;
  assert.equal(screen.data.status, 'Gestoppt.');
});

test('Final German transcript is scoped and returned Hebrew audio uses the fixed origin', async () => {
  let sent;
  const screen = pilot({gatewayOrigin:'https://example.test',
    SpeechRecognition: class { start() {} stop() {} },
    fetch: async (url, options) => { sent = {url, options}; return {ok:true,
      json:async () => ({answer:'Der Tages-Daf ist Arakhin 11.', reference:'ערכין דף 11'})}; }
  });
  screen.token = 'fixture';
  screen.playProbe = url => { screen.probe = url; };
  screen.listen();
  const recognition = screen.recognition;
  assert.equal(recognition.lang, 'de-DE');
  assert.equal(screen.data.status, 'Sprich: Heute lernen.');
  recognition.onresult({resultIndex:0, results:[{isFinal:true, 0:{transcript:'Beginne Daf Yomi'}}]});
  await new Promise(resolve => setImmediate(resolve));
  assert.equal(sent.url, 'https://example.test/v1/ask');
  assert.deepEqual(JSON.parse(sent.options.body).allowed_sources, ['daf-yomi']);
  assert.equal(screen.data.reference, 'ערכין דף 11');
  assert.equal(screen.probe, 'https://example.test/audio/ohev.ogg');
});

test('Temple-only pairing, pending approval, audio, stop and speech', async () => {
  const replies = [
    {ok:true, json:async () => ({code:'001234', device_key:'device-test'})},
    {ok:false, status:409},
    {ok:true, status:204}
  ];
  const screen = pilot({gatewayOrigin:'https://example.test',
    fetch:async () => replies.shift(), SpeechRecognition: class { start() {} abort() {} }});
  const press = code => screen.onKeyUp({code});
  await press('Enter');
  assert.equal(screen.data.pairCode, '001234');
  assert.equal(screen.data.action, 'Kopplung prüfen');
  await press('Enter');
  assert.match(screen.data.status, /PC freigeben/);
  await press('Enter');
  assert.equal(screen.data.action, 'Sprechen');
  await press('Enter');
  assert.equal(screen.data.busy, true);
  press('ArrowDown');
  assert.equal(screen.data.action, 'Audioprobe');
  press('ArrowDown');
  await press('Enter');
  assert.equal(screen.data.status, 'Gestoppt.');
  screen.playProbe = src => { screen.src = src; };
  press('ArrowUp');
  await press('Enter');
  assert.equal(screen.src, '/assets/ohev.ogg');
  screen.onHide();
  assert.equal(screen.token, '');
});

test('Show the rejected transcript on the glasses and clear it on retry', async () => {
  const screen = pilot({gatewayOrigin:'https://example.test',
    SpeechRecognition: class { start() {} stop() {} },
    fetch:async () => ({ok:false, status:422})
  });
  screen.token = 'fixture';
  screen.listen();
  screen.recognition.onresult({results:[{isFinal:true, 0:{transcript:'Ein unbekannter Satz.'}}]});
  await new Promise(resolve => setImmediate(resolve));
  assert.equal(screen.data.status, 'Befehl nicht erkannt.');
  assert.equal(screen.data.reference, 'Gehört: Ein unbekannter Satz.');
  screen.listen();
  assert.equal(screen.data.reference, '');
  screen.recognition.onresult({results:[{isFinal:true, 0:{transcript:'  '}}]});
  assert.equal(screen.data.status, 'Keine Sprache erkannt.');
  assert.equal(screen.data.busy, false);
});
