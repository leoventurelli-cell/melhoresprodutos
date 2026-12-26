"""Assuntos que a equipe usa. Cada linha: busca | preço máximo | título | palavras obrigatórias | palavras proibidas | dicas."""
BRUTO = """
fone bluetooth|100|Fones Bluetooth|fone|capa,case,adaptador,espuma,suporte|Para exercício, procure proteção contra suor (IPX4 ou mais).;Some a bateria do fone com a do estojo para saber a duração real.;Se você faz muitas ligações, leia as avaliações sobre o microfone.
smartwatch|150|Smartwatches|smartwatch|pulseira avulsa,pelicula,película,carregador,cabo|Confirme se funciona com o seu celular, Android ou iPhone.;Medidas de saúde em modelos baratos são aproximadas e não substituem exame.;Pulseira de tamanho padrão é mais fácil de trocar.
caixa de som bluetooth|150|Caixas de som Bluetooth|caixa,som|suporte,capa,cabo|Para piscina ou praia, procure IPX5 ou mais.;Potência em watts RMS é a que vale para comparar.;Leia avaliações sobre a duração da bateria no volume alto.
carregador portatil|120|Carregadores portáteis|carregador,power bank,powerbank|capa,cabo avulso|10.000 mAh costuma dar perto de duas cargas num celular comum.;Procure o selo da Anatel no anúncio.;Em avião, vai na bagagem de mão.
camera de seguranca wifi|150|Câmeras de segurança Wi-Fi|camera,câmera|falsa,suporte avulso,cabo|Para a rua, precisa ser à prova de chuva.;A maioria só funciona em Wi-Fi 2,4 GHz.;Troque a senha de fábrica no primeiro dia.
teclado sem fio|150|Teclados sem fio|teclado|musical,capa,pelicula|Confirme se tem a tecla Ç, no padrão brasileiro.;Bluetooth dispensa adaptador; 2,4 GHz usa uma entrada USB.;Veja se a bateria é recarregável.
mouse sem fio|80|Mouses sem fio|mouse|pad,mousepad,tapete|Se a mão é grande, evite modelos mini.;Clique silencioso ajuda em lugar compartilhado.;Recarregável economiza pilhas.
ring light|100|Ring lights|ring,light|lampada avulsa|Para gravar de pé, confira a altura do tripé.;Três tons de luz resolvem a maioria dos vídeos.;Veja se o suporte de celular vem junto.
suporte notebook|80|Suportes para notebook|suporte|parede,tv|O topo da tela deve ficar perto da altura dos olhos.;Com o notebook alto, você vai precisar de teclado separado.;Alumínio é firme; plástico é mais leve para carregar.
air fryer|400|Air fryers|fritadeira|forma,papel,cesto,forro,silicone,tapete,capa,suporte|Até 4 litros atende uma ou duas pessoas; para família, procure acima disso.;Confira se é 127 V ou 220 V: a maioria não é bivolt.;Cesto removível e antiaderente facilita muito a limpeza.
aspirador de po|250|Aspiradores de pó|aspirador|filtro avulso,saco,refil|Filtro lavável economiza com reposição.;Vertical é prático no dia a dia, e o de carro não substitui o de casa.;Veja o tamanho do cabo ou a duração da bateria.
garrafa termica|80|Garrafas térmicas|garrafa|tampa avulsa,refil,borracha,canudo inox,porta-garrafa,bolsa termica|Para café na mesa, 1 litro costuma servir bem uma família pequena; para levar na bolsa, prefira 500 ml.;Inox por dentro resiste melhor a quedas do que ampola de vidro.;Veja no anúncio por quantas horas mantém quente e frio, porque os dois tempos são diferentes.
luminaria de mesa|80|Luminárias de mesa|luminaria,luminária,abajur|lampada avulsa|Para estudar, prefira luz neutra; para o quarto, luz amarela descansa mais.;Modelo recarregável evita fio na mesa, mas perde força com o tempo.;Haste flexível ajuda a tirar a sombra da mão.
organizador de gaveta|60|Organizadores de gaveta|organizador|carro,cabo|Meça largura, fundo e altura da gaveta antes de comprar.;Módulos soltos se adaptam melhor do que uma peça única.;Plástico liso é mais fácil de lavar do que tecido.
mochila notebook|150|Mochilas para notebook|mochila|chaveiro,infantil|Confira as polegadas do seu notebook e a medida do bolso acolchoado.;Alça larga e costas acolchoadas fazem diferença em trajeto longo.;Resistente à água não quer dizer à prova d'água.
panela de pressao|200|Panelas de pressão|panela|borracha,valvula,válvula,pino,tampa avulsa|Procure o selo do Inmetro no produto.;De 4 a 5 litros costuma servir até quatro pessoas.;Se o fogão é de indução, confirme se o fundo é compatível.
jogo de panelas|300|Jogos de panelas|panela|infantil,brinquedo,tampa avulsa|Conte as peças que são panelas de verdade: tampas e utensílios entram na soma do anúncio.;Fundo mais grosso distribui melhor o calor.;Antiaderente dura mais com colher de silicone ou madeira.
kit ferramentas|150|Kits de ferramentas|ferramenta|infantil,brinquedo|Para casa, martelo, alicate, chaves e trena já resolvem quase tudo.;Maleta com encaixes evita perder peças.;Número alto de peças costuma incluir muitas pontas pequenas.
furadeira parafusadeira|250|Furadeiras e parafusadeiras|furadeira,parafusadeira|broca avulsa,kit brocas,bateria avulsa|Para furar parede de concreto, procure função impacto.;Duas baterias evitam parar o serviço no meio.;Veja se vem com brocas ou se são vendidas à parte.
travesseiro|100|Travesseiros|travesseiro|fronha avulsa,capa|Quem dorme de lado costuma precisar de um mais alto.;Veja se a capa sai para lavar.;Na dúvida entre firme e macio, leia as avaliações de quem dorme na mesma posição que você.
jogo de cama casal|150|Jogos de cama de casal|jogo,lençol,lencol|solteiro|Meça a altura do colchão para o elástico prender bem.;Algodão respira mais; microfibra seca mais rápido.;Confira se as fronhas estão incluídas e quantas são.
toalha de banho|100|Toalhas de banho|toalha|mesa,papel|Gramatura mais alta enxuga mais, mas demora a secar.;Compare a medida: toalha banhão é maior que a comum.;Lave antes do primeiro uso para melhorar a absorção.
ventilador|200|Ventiladores|ventilador|helice avulsa,hélice avulsa,capa|Confira a voltagem antes de fechar o pedido.;Para dormir, leia avaliações sobre barulho.;De mesa serve para área pequena; de coluna alcança mais longe.
mixer|150|Mixers|mixer|som,mesa de som,batedor avulso|Haste de inox aguenta alimentos quentes melhor do que plástico.;Copo e triturador aumentam o uso.;Confira a voltagem.
liquidificador|200|Liquidificadores|liquidificador|copo avulso,lamina,lâmina,borracha,infantil,brinquedo|Copo de vidro não pega cheiro; o de plástico é mais leve.;Para gelo, procure potência maior e função pulsar.;Confira a voltagem.
cafeteira|250|Cafeteiras|cafeteira|filtro,jarra avulsa,capsula,cápsula,borracha|Italiana faz café forte no fogão e não gasta energia elétrica.;Nas de cápsula, some o preço das cápsulas no mês.;Nas elétricas, confira a voltagem.
balanca de cozinha|50|Balanças de cozinha|balança,balanca|corporal,banheiro|Função tara desconta o peso da vasilha.;Precisão de 1 grama basta para a maioria das receitas.;Veja que tipo de pilha ela usa.
tapete para sala|200|Tapetes para sala|tapete|carro,mouse,yoga|Marque a medida no chão com fita antes de comprar.;Pelo baixo é mais fácil de limpar.;Se o piso é liso, use base antiderrapante.
cortina blackout|150|Cortinas blackout|cortina|varão avulso,varao avulso,trilho|Some a largura da janela e uma folga para franzir.;Tecido escurece mais que plástico claro, mas pesa no varão.;Confira se o furo é ilhós ou argola.
varal de chao|150|Varais de chão|varal|prendedor,corda|Meça o varal aberto, não só fechado.;Abas laterais ajudam com lençol.;Aço com pintura boa demora mais a enferrujar.
tenis feminino|150|Tênis femininos|tenis,tênis|cadarço avulso,infantil,meia|Meça o pé em centímetros e compare com a tabela da loja.;Para caminhar, procure solado com amortecimento.;Leia se quem comprou achou a forma pequena.
tenis masculino|150|Tênis masculinos|tenis,tênis|cadarço avulso,infantil,meia|Meça o pé em centímetros e compare com a tabela da loja.;Para corrida, tênis casual não serve bem.;Leia se quem comprou achou a forma pequena.
bolsa feminina|120|Bolsas femininas|bolsa|termica,térmica,organizador|Confira as medidas: foto engana no tamanho.;Alça transversal deixa as mãos livres.;Material sintético pede pano úmido, sem álcool.
carteira masculina|80|Carteiras masculinas|carteira|chaveiro|Se usa no bolso da frente, prefira modelo fino.;Conte quantos cartões você leva de verdade.;Proteção RFID é um extra, não uma necessidade.
necessaire|60|Necessaires|necessaire,nécessaire|infantil|Para viagem, gancho para pendurar ajuda muito.;Forro impermeável salva quando algo vaza.;Transparente facilita na inspeção do aeroporto.
mala de bordo|250|Malas de bordo|mala|capa,balança,tag|Confira as medidas aceitas pela sua companhia aérea.;Quatro rodas giram; duas aguentam melhor calçada ruim.;O peso da mala vazia conta no limite.
brinquedo educativo|80|Brinquedos educativos|brinquedo,educativo|pet,gato,cachorro|Respeite a idade indicada na embalagem.;Para menores de 3 anos, nada de peças pequenas.;Procure o selo do Inmetro.
cama pet|120|Camas para pet|cama|capa avulsa|Meça o animal deitado e some uns 20 cm.;Capa removível facilita a lavagem.;Fundo antiderrapante evita susto em piso liso.
bebedouro pet|120|Bebedouros para pet|bebedouro,fonte|filtro avulso,refil|Gatos costumam gostar de água corrente.;Some o preço dos filtros de reposição.;Desmonte e lave toda semana.
lixeira automatica|150|Lixeiras com sensor|lixeira|saco,refil|Confira os litros: cozinha pede 10 ou mais.;Veja quantas pilhas usa.;Balde interno removível ajuda na limpeza.
"""


def temas():
    import re
    import unicodedata
    saida = []
    for l in BRUTO.strip().splitlines():
        busca, maximo, titulo, exige, tira, dicas = l.split("|")
        slug = re.sub(r"[^a-z0-9]+", "-", unicodedata.normalize("NFD", titulo).encode("ascii", "ignore").decode().lower()).strip("-")
        saida.append({"busca": busca, "max": int(maximo), "titulo": titulo, "slug": f"{slug}-ate-{maximo}-reais",
                      "exige": exige.split(","), "tira": tira.split(","), "dicas": re.split(r";(?! )", dicas)})
    return saida
