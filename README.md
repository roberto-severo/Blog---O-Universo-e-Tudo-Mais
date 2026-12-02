# O Universo e Tudo Mais

Blog sobre memórias, ideias, o universo e tudo mais. Crônicas do cotidiano passadas pelo filtro da cabeça do Roberto, quase sempre com viés cômico.

## Onde está cada coisa

- `site/index.html`: a página do blog, como está publicada no Claude (visual noir, preto e branco).
- `site/img/`: as 27 imagens célebres que a capa sorteia (sem repetir até mostrar todas), todas de domínio público e convertidas para preto e branco:
  - Fotografias da coleção aberta do Getty Museum: Dorothea Lange, Eadweard Muybridge, Timothy O'Sullivan, Felice Beato, Adolphe Braun, Peter Henry Emerson e Fedele Azari.
  - Pinturas: Leonardo da Vinci (Mona Lisa, A última ceia, Dama com arminho), Michelangelo, Caspar David Friedrich, Bruegel, Caravaggio (duas), Jacques-Louis David, Velázquez, Fragonard, Monet, Arcimboldo, Waterhouse, Van Gogh, Munch, Hokusai e Turner.
  - Outras: retrato de Grace Hopper (Marinha dos EUA) e o Campo Profundo do Hubble (NASA).
- `posts/`: cópia das crônicas, um arquivo Markdown por texto, com título, assunto e data no cabeçalho.

## Como funciona hoje

O site roda como um artifact privado no Claude. As crônicas escritas pelo botão "Escrever crônica" ficam guardadas no banco de dados do Claude, e só o dono (ou quem tiver permissão de edição) pode escrever, editar ou apagar. A pasta `posts/` é uma cópia atualizada quando pedida, e já serve de base para hospedar o blog em outro lugar no futuro.

Fora do Claude, `site/index.html` mostra o visual e as fotos, mas não carrega as crônicas nem o botão de escrever, porque esses dependem do banco e do login do Claude.

## Site público (GitHub Pages)

- `docs/`: a versão pública, só leitura, servida pelo GitHub Pages. Lê as crônicas de `docs/posts.json`.
- `scripts/gerar_publico.py`: gera `docs/index.html` a partir de `site/index.html` (rodar depois de mudar o visual).
- `scripts/sincronizar.py PASTA`: recebe as crônicas exportadas do banco do Claude (um JSON por crônica) e atualiza `docs/posts.json`, `posts/` e `posts/desenhos/`, apagando o que foi excluído.

As crônicas continuam sendo escritas no site do Claude. Toda noite uma tarefa agendada copia as mudanças para cá; também dá para pedir a cópia na hora.
