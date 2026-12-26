# E-books do Leonardo: como fazer

## Livros publicados
| Livro | Preço | Página | Checkout |
|---|---|---|---|
| Robô de trading: como testar antes de arriscar seu dinheiro | 19,90 | robo.html | https://pay.kiwify.com.br/qTHDASN |
| Meu primeiro robô de trading: da ideia no papel ao MetaTrader 5 | 29,90 | robo2.html | https://pay.kiwify.com.br/8s0TyAd |

## Fila de temas (marcar com x quando publicado)
- [ ] Emagrecimento: comer melhor sem dieta radical
- [ ] Fitness: treino em casa para quem está começando
- [ ] Saúde: dormir melhor
- [ ] Beleza: rotina de pele simples e barata
- [ ] Robôs, livro 3: quanto arriscar (tamanho da operação e limites de perda)
- [ ] Compras: como comprar pela internet sem cair em golpe

## Padrão
- 18 a 25 páginas A4, português simples, tabelas, exercícios, plano com lista para marcar, perguntas, glossário e aviso.
- Capa em SVG 1600x2400, no estilo de capa-livro1.svg e capa-livro2.svg, com cor própria. Autor: Leonardo Venturelli.
- Imagem da Kiwify: 1200x1000, fundo amarelo #ffd23f, capa à direita e frase curta à esquerda.
- Página de venda: copiar robo2.html, trocar textos, capa, cor (--red) e link; incluir no sitemap (sitemap.xml e equipe/vitrinista.py).

- Depois de aprovado: incluir o livro na seção "Nossos e-books" do index.html e na lista LIVROS de equipe/pinos.py (Pinterest).

## Kiwify (navegador embutido)
1. Produtos > Criar produto > pagamento único, área de membros da Kiwify, nova área. Preencher nome, descrição (100 a 500 letras), página de vendas e preço.
2. Geral: categoria e imagem. Salvar.
3. Área de membros > Abrir editor: renomear o módulo "Configurando as Aulas" e a aula "Primeiros Passos"; anexar o PDF em Anexos; mensagem ao comprador; Salvar alterações; reabrir e conferir o anexo.
4. Aba Links: copiar o link de checkout e colocar na página de venda.
Envio de arquivo: cifrar o PDF (AES-GCM, chave nova, nunca gravada aqui), subir no ramo envio-temporario, baixar por raw.githubusercontent.com dentro da página, decifrar e colocar no campo de arquivo com DataTransfer. Nunca subir o PDF aberto neste repositório, que é público.
