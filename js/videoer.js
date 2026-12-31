// Når en video er lagt ut på YouTube, limer du inn ID-en mellom hermetegnene.
// ID-en er det som står etter "v=" i adressen: youtube.com/watch?v=ABC123 -> 'ABC123'
// Står feltet tomt, spilles filen i mappen "video" i stedet.
// "en" er for en egen engelsk video. Er den tom, viser den engelske siden den norske.
const YOUTUBE = {
  'kom-i-gang': { nb: '', en: '' },
  'smorer': { nb: '', en: '' },
  'navngiving': { nb: '', en: '' },
  'testtyper': { nb: '', en: '' },
  'duell': { nb: '', en: '' },
  'cup': { nb: '', en: '' },
  'produkttest': { nb: '', en: '' },
  'slip': { nb: '', en: '' },
  'lan': { nb: '', en: '' },
};

const VIDEOMAPPE = new URL('../video/', document.currentScript.src);
const SPRAK = document.documentElement.lang;

// Videoen hentes først når noen trykker på den. Da får ikke YouTube vite om andre besøkende.
for (const boks of document.querySelectorAll('.video[data-video]')) {
  boks.querySelector('button').addEventListener('click', () => {
    const navn = boks.dataset.video, id = YOUTUBE[navn][SPRAK] || YOUTUBE[navn].nb;
    let spiller;
    if (id) {
      spiller = document.createElement('iframe');
      spiller.src = 'https://www.youtube-nocookie.com/embed/' + encodeURIComponent(id) + '?autoplay=1&rel=0';
      spiller.allow = 'autoplay; encrypted-media; picture-in-picture; fullscreen';
      spiller.allowFullscreen = true;
      spiller.referrerPolicy = 'strict-origin-when-cross-origin';
    } else {
      spiller = document.createElement('video');
      spiller.src = VIDEOMAPPE + navn + '.mp4';
      spiller.controls = spiller.autoplay = spiller.playsInline = true;
    }
    spiller.title = boks.dataset.tittel;
    boks.replaceChildren(spiller);
    spiller.focus();
  });
}
