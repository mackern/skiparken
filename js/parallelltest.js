// Regner ut summen av to turer med fortegn, slik den skal legges inn i appen.
const felt = id => document.getElementById(id);
function regn() {
  const tur = n => (felt('foran' + n).value === 'A' ? 1 : -1) * Math.abs(Number(felt('cm' + n).value) || 0);
  const a = tur(1), b = tur(2), sum = a + b;
  const vis = x => (x < 0 ? '(−' + -x + ')' : x);
  const stykke = `${vis(a)} + ${vis(b)} = ${sum < 0 ? '−' + -sum : sum}`;
  const cm = Math.abs(sum), vinner = sum > 0 ? 'A' : 'B';
  const [overskrift, resten] = document.documentElement.lang === 'en'
    ? (sum === 0 ? ['The skis are even', 'Do another round if you can.'] : [`Ski ${vinner} wins by ${cm} cm`, `You enter ${cm} cm in the app.`])
    : (sum === 0 ? ['Skiene er like', 'Kjør gjerne en gang til.'] : [`Ski ${vinner} vinner med ${cm} cm`, `Du legger inn ${cm} cm i appen.`]);
  const svar = document.createElement('b');
  svar.textContent = overskrift;
  felt('svar').replaceChildren(svar, `${stykke}. ${resten}`);
}
for (const id of ['foran1', 'cm1', 'foran2', 'cm2']) felt(id).addEventListener('input', regn);
regn();
