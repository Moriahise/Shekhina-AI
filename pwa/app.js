const form = document.querySelector('form');
const output = document.querySelector('output');
const link = document.getElementById('source');
const reference = document.getElementById('ref');
form.addEventListener('submit', async event => {
  event.preventDefault();
  form.querySelector('button').disabled = true;
  link.hidden = true;
  link.removeAttribute('href');
  reference.textContent = '';
  output.textContent = 'Kalender wird geprüft …';
  try {
    const response = await fetch('/v1/ask', {
      method: 'POST', cache: 'no-store', redirect: 'error',
      headers: {'Content-Type':'application/json', Authorization:'Bearer ' + form.querySelector('#token').value},
      body: JSON.stringify({question: document.getElementById('question').value,
        on: document.getElementById('on').value, allowed_sources: ['daf-yomi']})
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
  } catch (error) { output.textContent = error.message; }
  finally { form.querySelector('button').disabled = false; }
});
if ('serviceWorker' in navigator) navigator.serviceWorker.register('/sw.js').catch(() => {});
