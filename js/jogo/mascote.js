// Capybara.digital: a Capybara viva, pintada em guache. Três poses do mesmo desenho (corpo, feliz e pensa) empilhadas;
// o CSS troca a pose com um esmaecido curto e faz a respiração e a mexerica balançar. Com "reduzir movimento" só troca a pose.
// feliz: cabeça erguida, olhos fechados de contente. pensa: cabeça inclinada (passa sozinha).
// murcha (erro): volta para a pose pensativa, sem festa e sem bronca.
import { h } from './ui.js';

const ESTADOS = ['feliz', 'pensa', 'murcha'];

export function capyVivo({ classe = '' } = {}) {
  const pose = n => h('img', { class: `cp-${n}`, src: `img/capybara-${n}.webp`, alt: '', width: 615, height: 450, decoding: 'async' });
  const el = h('div', { class: `capy-vivo ${classe}`, 'aria-hidden': 'true' }, h('div', { class: 'cp-respira' }, ['corpo', 'feliz', 'pensa'].map(pose)));
  let tempo = null, vez = 0;
  // só aparece quando as três poses carregaram: nunca um quadro vazio no meio da troca
  el.classList.add('cp-esperando');
  Promise.all([...el.querySelectorAll('img')].map(i => (i.decode ? i.decode() : Promise.resolve()).catch(() => {}))).then(() => el.classList.remove('cp-esperando'));
  return {
    el,
    reagir(tipo) {
      const minha = ++vez;
      el.classList.remove(...ESTADOS);
      if (!tipo || minha !== vez) return;
      el.classList.add(tipo);
      clearTimeout(tempo);
      // a alegria fica até a próxima resposta; o "pensando" e o erro passam sozinhos
      if (tipo !== 'feliz') tempo = setTimeout(() => el.classList.remove(tipo), 2400);
    },
  };
}
