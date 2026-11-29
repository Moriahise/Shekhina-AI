const form = document.querySelector('form');
const output = document.querySelector('output');
const link = document.getElementById('source');
const reference = document.getElementById('ref');
const answerCommentary = document.getElementById('answer-commentary');
form.addEventListener('submit', async event => {
  event.preventDefault();
  form.querySelector('button').disabled = true;
  answerCommentary.hidden = true;
  const on = document.getElementById('on').value;
  link.hidden = true;
  link.removeAttribute('href');
  reference.textContent = '';
  output.textContent = 'Kalender wird geprüft …';
  try {
    const response = await fetch('/v1/ask', {
      method: 'POST', cache: 'no-store', redirect: 'error',
      headers: {'Content-Type':'application/json', Authorization:'Bearer ' + form.querySelector('#token').value},
      body: JSON.stringify({question: document.getElementById('question').value,
        on, allowed_sources: ['daf-yomi']})
    });
    if (!response.ok) {
      const messages = {401:'Der Testcode fehlt oder ist abgelaufen.',404:'Für dieses Datum fehlt eine geprüfte Ausgabe.',
        422:'Prüfe Datum und Befehl „Beginne Daf Yomi“.'};
      throw Error(messages[response.status] || 'Das Gateway ist nicht verfügbar.');
    }
    const answer = await response.json();
    output.textContent = answer.answer;
    reference.textContent = answer.reference;
    link.href = answer.citation;
    link.hidden = false;
    answerCommentary.dataset.on = on;
    answerCommentary.hidden = false;
  } catch (error) { output.textContent = error.message; }
  finally { form.querySelector('button').disabled = false; }
});
if ('serviceWorker' in navigator) navigator.serviceWorker.register('/sw.js').catch(() => {});

const commentaryForm = document.getElementById('by-form');
const refInput = document.getElementById('by-ref');
const dayLabel = document.getElementById('by-day');
const sides = document.getElementById('by-sides');
const status = document.getElementById('by-status');
const passages = document.getElementById('by-passages');
const source = document.getElementById('by-original');
let readerRequest = 0;

function clearPassage() {
  source.hidden = true;
  source.removeAttribute('href');
  passages.replaceChildren();
  status.textContent = '';
}

async function showDaf(on) {
  const request = ++readerRequest;
  sides.replaceChildren();
  clearPassage();
  refInput.value = '';
  dayLabel.textContent = 'Kalender wird geladen …';
  dayLabel.scrollIntoView({block:'center'});
  try {
    const response = await fetch('/v1/dafyomi/today' + (on ? '?on=' + encodeURIComponent(on) : ''));
    if (!response.ok) throw Error(response.status === 404
      ? 'Dieses Datum liegt außerhalb des verfügbaren Kalenders.' : 'Kalender nicht erreichbar.');
    const day = await response.json();
    if (request !== readerRequest) return;
    const refs = day.references.filter(ref => /^(?:Arakhin|Bekhorot) [0-9]+[ab]$/.test(ref));
    dayLabel.textContent = day.label.en + (refs.length ? ' · Amud wählen' : ' · Für diesen Daf ist kein Kommentarband eingebunden.');
    for (const ref of refs) {
      const side = document.createElement('button');
      side.type = 'button';
      side.textContent = ref;
      side.onclick = () => {
        refInput.value = ref;
        commentaryForm.requestSubmit();
      };
      sides.append(side);
    }
  } catch (error) {
    if (request === readerRequest) dayLabel.textContent = error.message;
  }
}

document.getElementById('by-today').onclick = () => showDaf();
answerCommentary.onclick = () => showDaf(answerCommentary.dataset.on);
commentaryForm.addEventListener('submit', async event => {
  event.preventDefault();
  const request = ++readerRequest;
  if (!Array.from(sides.children).some(side => side.textContent === refInput.value.trim())) {
    sides.replaceChildren();
    dayLabel.textContent = '';
  }
  clearPassage();
  status.textContent = 'Fundstelle wird geprüft …';
  try {
    const ref = refInput.value.trim();
    const response = await fetch('/v1/ben-yehoyada/' + encodeURIComponent(ref));
    if (!response.ok) {
      const errors = {404:'Diese Stelle liegt außerhalb der erfassten Ausgabe.',
        422:'Bitte Traktat, Daf und Amud eingeben, etwa „Arakhin 6a“ oder „Bekhorot 4a“.'};
      throw Error(errors[response.status] || 'Die Quelle ist gerade nicht erreichbar.');
    }
    const result = await response.json();
    if (request !== readerRequest) return;
    status.textContent = result.status === 'present' ? result.ref + ' · ' + result.edition :
      result.ref + ' · In dieser Ausgabe ist für diesen Amud kein Kommentar überliefert.';
    for (const passage of result.passages) {
      const paragraph = document.createElement('p');
      paragraph.lang = 'he';
      paragraph.dir = 'rtl';
      paragraph.style.whiteSpace = 'pre-line';
      paragraph.textContent = passage.display_text;
      const locator = document.createElement('a');
      locator.href = passage.source_url;
      locator.textContent = 'Original · Zeile ' + passage.line;
      passages.append(paragraph, locator);
    }
    source.href = result.source_url;
    source.hidden = false;
  } catch (error) {
    if (request === readerRequest) status.textContent = error.message;
  }
});

document.getElementById('pair-form').addEventListener('submit', async event => {
  event.preventDefault();
  const token = document.getElementById('token');
  const code = document.getElementById('pair-code');
  const status = document.getElementById('pair-status');
  const button = event.currentTarget.querySelector('button');
  if (!token.value) {
    status.textContent = 'Gib oben den Testcode aus PowerShell ein.';
    token.focus();
    return;
  }
  button.disabled = true;
  try {
    const response = await fetch('/v1/pair/approve', {
      method: 'POST', cache: 'no-store', redirect: 'error',
      headers: {'Content-Type':'application/json', Authorization:'Bearer ' + token.value},
      body: JSON.stringify({code: code.value})
    });
    if (!response.ok) {
      const errors = {401:'Testcode aus PowerShell prüfen. Er gilt 15 Minuten.',
        404:'Ziffern prüfen. Der Brillencode gilt drei Minuten.'};
      throw Error(errors[response.status] || 'Freigabe fehlgeschlagen.');
    }
    code.value = '';
    status.textContent = 'Freigegeben. Auf der Brille „Kopplung prüfen“ anklicken.';
  } catch (error) { status.textContent = error.message; }
  finally { button.disabled = false; }
});
