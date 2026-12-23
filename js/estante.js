// O endereço manda: #keeper abre o CD do KEEPER, qualquer outro mostra a estante.
const raiz = document.documentElement;
const legenda = document.querySelector('.legenda');
const lombadas = [...document.querySelectorAll('.lombadas a')];
const idioma = document.querySelector('.idioma');
const outroIdioma = idioma.getAttribute('href');
const titulo = document.title;
const semMovimento = matchMedia('(prefers-reduced-motion: reduce)');
let aberto = null;
let altura = 0;

const idDoEndereco = () => decodeURIComponent(location.hash.slice(1));
const lombadaDe = (cd) => lombadas.find((a) => a.hash === '#' + cd.id);

function trocar(cd) {
  aberto?.classList.remove('aberto');
  cd?.classList.add('aberto');
  raiz.classList.toggle('lendo', !!cd);
  document.title = cd ? `${cd.querySelector('h2 .so-leitor').textContent}, Daniel Santos` : titulo;
  idioma.href = outroIdioma + (cd ? '#' + cd.id : '');
  for (const a of document.querySelectorAll('.pilha a')) {
    if (cd && a.hash === '#' + cd.id) a.setAttribute('aria-current', 'page');
    else a.removeAttribute('aria-current');
  }
  const anterior = aberto;
  aberto = cd;
  if (cd) {
    scrollTo(0, 0);
    cd.querySelector('h2').focus({ preventScroll: true });
  } else if (anterior) {
    const destino = document.getElementById(idDoEndereco());
    if (destino && destino.id !== 'estante') destino.scrollIntoView();
    else {
      scrollTo(0, altura);
      lombadaDe(anterior).focus({ preventScroll: true });
    }
  }
}

function abrirPeloEndereco() {
  const el = document.getElementById(idDoEndereco());
  const cd = el?.classList.contains('cd') ? el : null;
  if (cd === aberto) return;
  if (!aberto) altura = scrollY;
  if (!document.startViewTransition || semMovimento.matches) return trocar(cd);

  // A mesma peça antes e depois: a lombada vira capa, e a capa volta a ser lombada.
  const antes = aberto ? aberto.querySelector('.capa') : lombadaDe(cd);
  const depois = cd ? cd.querySelector('.capa') : lombadaDe(aberto);
  antes.style.viewTransitionName = 'cd';
  document.startViewTransition(() => {
    antes.style.viewTransitionName = '';
    trocar(cd);
    depois.style.viewTransitionName = 'cd';
  }).finished.finally(() => { depois.style.viewTransitionName = ''; });
}

for (const a of lombadas) {
  const mostrar = () => { legenda.textContent = a.dataset.frase; };
  const limpar = () => { legenda.textContent = legenda.dataset.padrao; };
  a.addEventListener('pointerenter', mostrar);
  a.addEventListener('pointerleave', limpar);
  a.addEventListener('focus', mostrar);
  a.addEventListener('blur', limpar);
}
addEventListener('keydown', (e) => { if (e.key === 'Escape' && aberto) location.hash = 'estante'; });
history.scrollRestoration = 'manual';
addEventListener('hashchange', abrirPeloEndereco);
const inicial = document.getElementById(idDoEndereco());
if (inicial?.classList.contains('cd')) trocar(inicial);
