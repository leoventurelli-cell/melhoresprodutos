# E-books do Leonardo: como fazer

## Livros publicados
| Livro | Preço | Página | Checkout |
|---|---|---|---|
| Robô de trading: como testar antes de arriscar seu dinheiro | 19,90 | robo.html | https://pay.kiwify.com.br/qTHDASN |
| Meu primeiro robô de trading: da ideia no papel ao MetaTrader 5 | 29,90 | robo2.html | BLOQUEADO pela Kiwify em 27/12/2026: fora do site e do Pinterest |
| Chega de dieta maluca: 30 dias para comer melhor e se mexer mais | 24,90 | dieta.html | cadastrado, checkout indisponivel (https://pay.kiwify.com.br/po2tarm) |

## Fila de temas (marcar com x quando publicado)
- aguardando ok: Chega de dieta maluca (emagrecimento e fitness). Pronto, mas sem plataforma: checkout da conta Kiwify indisponivel desde 27/12/2026. Nao fazer livro novo ate resolver onde vender.
- [ ] Saúde: dormir melhor
- [ ] Beleza: rotina de pele simples e barata
- [ ] Compras: como comprar pela internet sem cair em golpe

## Regras da Kiwify (ler antes de escolher tema, titulo e texto)
Politica: https://kiwify.com.br/politica-de-conteudo/ (conferir de novo a cada livro, porque muda). Proibido, entre outros:
- day trade ou qualquer estrategia de compra e venda de curto prazo, mesmo educativa. NAO fazer mais livros de trading ou robos na Kiwify;
- promessa de perda rapida de peso, de cura ou de enriquecimento; automedicacao ou tratamento sem comprovacao;
- loterias e apostas; piramide; conteudo que leve o comprador para fora por link externo;
- imagem, voz ou nome de menor de 18 anos; conteudo de baixa qualidade ou insuficiente.
Se um produto for bloqueado, nao recadastrar com outro nome: falar com o suporte.

## Regras da Hotmart (lidas em 27/12/2026; conferir de novo)
- Nao aceita conteudo ministrado por quem nao cumpre as condicoes legais da profissao: saude, nutricao e treino pedem profissional habilitado como autor ou revisor.
- Pode deixar pendente conteudo generico ou gerado por IA: precisa de experiencia real, exemplos e aprofundamento do autor. Nao esconder o uso de IA se perguntarem.
- Sem promessa de cura, resultado garantido ou lucro.
Politica: https://hotmart.com/pt-br/legal/politicas-de-uso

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
