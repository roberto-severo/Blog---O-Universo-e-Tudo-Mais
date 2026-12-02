# O Universo e Tudo Mais

Blog sobre memórias, ideias, o universo e tudo mais. Crônicas do cotidiano passadas pelo filtro da cabeça do Roberto, quase sempre com viés cômico.

## Onde está cada coisa

- `site/index.html`: a página do blog, como está publicada no Claude (visual noir, preto e branco).
- `site/img/`: as fotografias célebres que a capa sorteia a cada visita. São sete fotos de domínio público da coleção aberta do Getty Museum: Dorothea Lange, Eadweard Muybridge, Timothy O'Sullivan, Felice Beato, Adolphe Braun, Peter Henry Emerson e Fedele Azari.
- `posts/`: cópia das crônicas, um arquivo Markdown por texto, com título, assunto e data no cabeçalho.

## Como funciona hoje

O site roda como um artifact privado no Claude. As crônicas escritas pelo botão "Escrever crônica" ficam guardadas no banco de dados do Claude, e só o dono (ou quem tiver permissão de edição) pode escrever, editar ou apagar. A pasta `posts/` é uma cópia atualizada quando pedida, e já serve de base para hospedar o blog em outro lugar no futuro.

Fora do Claude, `site/index.html` mostra o visual e as fotos, mas não carrega as crônicas nem o botão de escrever, porque esses dependem do banco e do login do Claude.
