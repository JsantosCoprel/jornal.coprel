#!/usr/bin/env python3
"""Build script for Jornal Coprel - Digital newspaper with article previews and full pages."""
import json, pathlib, hashlib

HERE = pathlib.Path(__file__).parent
logo_b64 = (HERE / "logo_b64.txt").read_text().strip()
cw_json  = (HERE / "cw_data.json").read_text().strip()

from svg_illustrations import svg_art, ARTICLE_SVG_MAP

NAVY  = "#1B1464"
LIME  = "#C5E505"
PAPER = "#FAF7F0"
INK   = "#1a1a1a"
edition_date = "14 de Dezembro de 2026"
edition_num  = "Edição Nº 01"

# ── ARTICLES DATA ──────────────────────────────────────────────
# Each article is a dict with: id, section, title, subtitle, byline, img_class, img_label, lead, body (list of paragraphs), related (list of ids)
ARTICLES = [
  {
    "id": "nova-marca",
    "section": "capa",
    "featured": True,
    "title": "Coprel apresenta nova identidade visual e reforça conexão com o cooperado",
    "subtitle": "Nova marca foi revelada em evento com conselheiros e imprensa na sede social em Ibirubá, no dia 24 de novembro",
    "byline": "Redação Jornal Coprel",
    "img_class": "energia",
    "img_label": "Nova identidade visual da Coprel",
    "img_url": "https://images.unsplash.com/photo-1560179707-f14e90ef3623?w=800&h=450&fit=crop",
    "lead": "Com um espírito de evolução permanente, a Coprel reafirmou seu compromisso com a inovação ao apresentar sua nova identidade visual e verbal em um evento marcante na sede social em Ibirubá.",
    "body": [
      "Com um espírito de evolução permanente, a Coprel reafirmou seu compromisso com a inovação ao apresentar sua nova identidade visual e verbal em um evento marcante na sede social em Ibirubá. A apresentação reuniu mais de 150 casais de conselheiros consultivos de toda a área de atuação da cooperativa, além de representantes da imprensa regional.",
      "O evento deu sequência ao processo iniciado no dia anterior, quando os 442 colaboradores da cooperativa conheceram em primeira mão a nova marca. A coordenadora de Comunicação e Marketing, Raquel Lazzarotto, apresentou a identidade visual e verbal completa, acompanhada de materiais em áudio, vídeo e peças gráficas.",
      "A nova marca transmite a personalidade da Coprel: confiável, experiente e determinada, com um tom claro, cordial e engajador. A identidade engloba todo o conjunto de serviços da cooperativa, com suas três submarcas: Coprel Energia, Coprel Telecom e Coprel Soluções.",
      "O projeto de rebranding foi conduzido com ampla participação interna, envolvendo colaboradores de diferentes áreas que contribuíram com suas percepções sobre a essência da cooperativa. A identidade visual traduz em formas e cores a história de quase seis décadas de serviços essenciais para a comunidade gaúcha.",
      "\"A nova marca reafirma nossa essência cooperativista com um olhar voltado para o futuro. Somos uma cooperativa que gera energia, conecta pessoas e oferece soluções integradas\", destacou a coordenadora durante a apresentação.",
      "Fundada em 1968, a Coprel atende mais de 60 mil associados em mais de 70 municípios do norte e nordeste do Rio Grande do Sul, sendo referência nacional em cooperativismo de infraestrutura. A cooperativa opera em três frentes: distribuição de energia elétrica (Coprel Energia), telecomunicações e internet por fibra óptica (Coprel Telecom), e soluções empresariais (Coprel Soluções)."
    ],
    "related": ["leilao-energia", "linka-sap", "investimentos"]
  },
  {
    "id": "leilao-energia",
    "section": "capa",
    "title": "Cooperativas gaúchas realizam leilão conjunto para compra de energia",
    "byline": "Mercado de Energia",
    "img_class": "energia",
    "img_label": "Leilão de Energia Cooperativo",
    "img_url": "https://images.unsplash.com/photo-1473341304170-971dccb5ac1e?w=800&h=450&fit=crop",
    "lead": "O Leilão de Compra de Energia Elétrica nº 02/2026 reúne Coprel, Cooperluz, Cermissões, Certhil e Creral como compradoras.",
    "body": [
      "A atuação conjunta das cooperativas gaúchas ganhou uma nova frente no mercado de energia. O Leilão de Compra de Energia Elétrica nº 02/2026 reúne Coprel, Cooperluz, Cermissões, Certhil e Creral como compradoras, buscando contratação de energia para atendimento dos seus mercados entre setembro e dezembro de 2026.",
      "O edital contempla cinco produtos independentes e estabelece uma estrutura conjunta para a realização da sessão eletrônica, demonstrando a força da intercooperação no setor elétrico gaúcho.",
      "A iniciativa é um exemplo prático do princípio cooperativista de intercooperação: ao unirem forças no mercado de energia, as cinco cooperativas conseguem melhores condições de negociação e maior segurança no abastecimento de seus mercados.",
      "Cada cooperativa adquire um produto específico de acordo com sua necessidade, mas o processo é centralizado, o que reduz custos operacionais e aumenta o poder de barganha do grupo. O modelo pode servir de referência para cooperativas de outros estados."
    ],
    "related": ["nova-marca", "pch-jacui", "cooperativas-711mw"]
  },
  {
    "id": "investimentos",
    "section": "capa",
    "title": "Coprel prevê mais de R$ 193 milhões em investimentos",
    "byline": "Desenvolvimento Regional",
    "img_class": "energia",
    "img_label": "Investimentos da Coprel",
    "img_url": "https://images.unsplash.com/photo-1454165804606-c3d57bc86b40?w=800&h=450&fit=crop",
    "lead": "Com sede em Ibirubá e atendendo a 72 cidades do RS, a Coprel estima investimentos de aproximadamente R$ 193,5 milhões.",
    "body": [
      "Com sede em Ibirubá e atendendo a 72 cidades do Rio Grande do Sul, a Coprel estima investimentos de aproximadamente R$ 193,5 milhões. Os valores são validados pelos conselhos da cooperativa, reforçando o modelo de governança participativa.",
      "Na Coprel Geração, o destaque é a conclusão das obras da PCH Santo Antônio do Jacuí, que ampliará a capacidade de geração própria da cooperativa. O investimento em infraestrutura de geração é estratégico para garantir a autossuficiência energética da cooperativa.",
      "Na frente de distribuição, os investimentos contemplam ampliação e manutenção da rede elétrica, instalação de novos transformadores e modernização de subestações. A Coprel Telecom também recebe aportes significativos para expansão da rede de fibra óptica, especialmente em áreas rurais.",
      "O volume de investimentos reflete a solidez financeira da cooperativa e seu compromisso com o desenvolvimento das comunidades que atende. A decisão de investir é tomada de forma participativa, com aprovação dos cooperados em assembleia."
    ],
    "related": ["nova-marca", "pch-jacui"]
  },
  {
    "id": "cooperativas-711mw",
    "section": "energia",
    "featured": True,
    "title": "Cooperativas expandem geração própria e alcançam 711 MW no Brasil",
    "subtitle": "Levantamento aponta mais de mil cooperativas com geração própria de eletricidade em 6.503 empreendimentos",
    "byline": "Setor Elétrico Cooperativo",
    "img_class": "energia",
    "img_label": "Geração de energia cooperativa",
    "img_url": "https://images.unsplash.com/photo-1509391366360-2e959784a276?w=800&h=450&fit=crop",
    "lead": "O cooperativismo brasileiro consolida sua presença no setor elétrico com 1.017 cooperativas gerando eletricidade.",
    "body": [
      "O cooperativismo brasileiro consolida sua presença no setor elétrico. Um levantamento identificou 1.017 cooperativas com geração própria de eletricidade, 111 a mais que em 2024, distribuídas em 6.503 empreendimentos pelo país. Ao longo de 2026, novos investimentos ampliaram essa infraestrutura.",
      "As perspectivas de crescimento da geração distribuída aparecem no Plano Decenal de Expansão de Energia 2036, sinalizando o papel cada vez mais relevante das cooperativas na matriz energética nacional.",
      "Iniciativas de geração a partir de resíduos agroindustriais demonstraram resultados econômicos associados à utilização de fontes renováveis, com benefícios equivalentes a milhões de reais em economia de eletricidade.",
      "O modelo cooperativista permite que pequenos produtores rurais participem diretamente da cadeia de geração de energia, transformando propriedades em unidades geradoras que contribuem para a sustentabilidade da matriz energética.",
      "No Rio Grande do Sul, cooperativas como a Coprel lideram esse movimento, combinando geração hídrica com investimentos em energia solar e outras fontes renováveis. A diversificação é estratégica para reduzir a dependência de uma única fonte e garantir segurança energética."
    ],
    "related": ["pch-jacui", "transicao-energetica", "cooperativas-infraestrutura"]
  },
  {
    "id": "pch-jacui",
    "section": "energia",
    "title": "PCH Santo Antônio do Jacuí: nova usina reforça geração da Coprel",
    "byline": "Coprel Geração",
    "img_class": "energia",
    "img_label": "PCH Santo Antônio do Jacuí",
    "img_url": "https://images.unsplash.com/photo-1504275107627-0c2ba7a43dba?w=800&h=450&fit=crop",
    "lead": "A Coprel avança na conclusão da PCH Santo Antônio do Jacuí, ampliando o parque de 12 pequenas centrais hidrelétricas.",
    "body": [
      "A Coprel avança na conclusão das obras da PCH Santo Antônio do Jacuí, ampliando o parque de 12 pequenas centrais hidrelétricas. O investimento reforça a estratégia de diversificação da matriz de geração, que combina fontes hídricas com projetos em energias renováveis.",
      "A cooperativa coloca sua expertise à disposição de empresas e consumidores que, com a abertura do mercado livre, passam a ter o direito de escolher de quem comprar energia.",
      "A nova PCH representará um incremento significativo na capacidade de geração própria da Coprel, fortalecendo a posição da cooperativa como uma das maiores geradoras entre as cooperativas de eletrificação do país.",
      "O projeto segue rigorosos padrões ambientais e sociais, incluindo programas de compensação ambiental e monitoramento da fauna e flora na região do empreendimento."
    ],
    "related": ["cooperativas-711mw", "investimentos"]
  },
  {
    "id": "transicao-energetica",
    "section": "energia",
    "title": "Transição energética: cooperativas lideram caminho verde",
    "byline": "Sustentabilidade",
    "img_class": "energia",
    "img_label": "Energia renovável no RS",
    "img_url": "https://images.unsplash.com/photo-1466611653911-95081537e5b7?w=800&h=450&fit=crop",
    "lead": "O diretor Mateus Stefanello reforçou o compromisso da Coprel com energia limpa durante a Jornada Nacional de Inovação.",
    "body": [
      "O diretor Mateus Stefanello reforçou o compromisso da Coprel com a transição energética durante a Jornada Nacional de Inovação da Indústria, promovida por Instituto Agregar, Instituto Aliança Empresarial, Sistema FIERGS e CNI.",
      "A expansão das energias renováveis, a modernização das redes e o crescimento da demanda tornam o setor elétrico cada vez mais estratégico, e as cooperativas estão na vanguarda dessa transformação.",
      "\"Inovação e energia limpa são os pilares para impulsionar o desenvolvimento regional. As cooperativas estão posicionadas estrategicamente nessa transição\", destacou Stefanello durante o evento.",
      "O Brasil possui uma das matrizes elétricas mais renováveis do mundo, e o cooperativismo tem papel central nesse cenário. A Coprel investiga tecnologias como armazenamento de energia e redes inteligentes para tornar a distribuição ainda mais eficiente."
    ],
    "related": ["cooperativas-711mw", "power-bi"]
  },
  {
    "id": "cooperativas-infraestrutura",
    "section": "energia",
    "title": "Cooperativas de infraestrutura são referência em distribuição de energia",
    "byline": "Cooperativismo Gaúcho",
    "img_class": "comunidade",
    "img_label": "Cooperativas gaúchas",
    "img_url": "https://images.unsplash.com/photo-1521791136064-7986c2920216?w=800&h=450&fit=crop",
    "lead": "As cooperativas de distribuição de energia atuam na zona rural de 369 municípios gaúchos, alcançando 75% do estado.",
    "body": [
      "As cooperativas de distribuição de energia atuam na zona rural de 369 municípios gaúchos, alcançando 75% do estado e beneficiando diretamente mais de 1 milhão de pessoas. Com 72 sedes municipais, essas cooperativas são o alicerce da infraestrutura no interior do Rio Grande do Sul.",
      "A relevância dos serviços motivou visitas técnicas de coordenadores nacionais, que destacaram a preocupação das cooperativas com os anseios dos cooperados e a qualidade dos serviços prestados nas comunidades rurais.",
      "O modelo cooperativista de distribuição garante que áreas rurais e de difícil acesso tenham o mesmo nível de atendimento que centros urbanos. A capilaridade das redes de distribuição cooperativas é um diferencial que beneficia toda a cadeia produtiva do agronegócio gaúcho."
    ],
    "related": ["cooperativas-711mw", "conexao-do-bem"]
  },
  {
    "id": "tapejara-fibra",
    "section": "telecom",
    "featured": True,
    "title": "Tapejara recebe 288 quilômetros de fibra óptica com investimento de R$ 4 milhões",
    "subtitle": "Programa Conecta Tapejara leva internet de alta velocidade ao meio rural, em parceria entre Coprel Telecom e Prefeitura",
    "byline": "Expansão Rural",
    "img_class": "telecom",
    "img_label": "Fibra óptica no interior de Tapejara",
    "img_url": "https://images.unsplash.com/photo-1558494949-ef010cbdcc31?w=800&h=450&fit=crop",
    "lead": "Em parceria com a Prefeitura de Tapejara, a Coprel Telecom oficializou a chegada da internet de fibra óptica de alta velocidade ao meio rural.",
    "body": [
      "Em parceria com a Prefeitura de Tapejara, a Coprel Telecom oficializou a chegada da internet de fibra óptica de alta velocidade ao meio rural do município. O programa Conecta Tapejara contou com investimento conjunto de R$ 4 milhões, sendo R$ 2 milhões do município e R$ 2 milhões da cooperativa.",
      "A Coprel Telecom é a operadora com melhor velocidade média em Tapejara, atingindo 187,37 Mbps segundo rankings independentes. A expansão rural é um dos pilares da atuação da cooperativa, que aproveita a sinergia com a rede de distribuição de energia para levar conectividade a regiões de difícil acesso.",
      "O programa Conecta Tapejara é modelo de parceria público-privada no setor de telecomunicações. A combinação de investimento municipal com a expertise técnica da Coprel Telecom permitiu uma implantação rápida e eficiente.",
      "A conectividade no campo transforma a realidade dos produtores rurais: acesso a previsão do tempo em tempo real, monitoramento remoto de equipamentos, telemedicina e ensino a distância são algumas das possibilidades abertas pela fibra óptica.",
      "A rede implantada é 100% fibra óptica, garantindo estabilidade e velocidade mesmo em horários de pico. Os moradores rurais agora contam com os mesmos planos e velocidades disponíveis na área urbana."
    ],
    "related": ["bndes-fust", "algar-parceria", "nao-me-toque"]
  },
  {
    "id": "algar-parceria",
    "section": "telecom",
    "title": "Parceria estratégica com Algar Telecom amplia capacidade de rede",
    "byline": "Infraestrutura",
    "img_class": "telecom",
    "img_label": "Parceria Algar e Coprel",
    "img_url": "https://images.unsplash.com/photo-1516321318423-f06f85e504b3?w=800&h=450&fit=crop",
    "lead": "Algar Telecom e Coprel Telecom firmaram parceria para aumentar a capacidade de rede de fibra óptica na região Sul.",
    "body": [
      "As operadoras regionais Algar Telecom e Coprel Telecom firmaram parceria para aumentar a capacidade de rede de fibra óptica na região Sul. A Algar fornecerá transporte de dados através de tecnologia DWDM, que otimiza o uso da fibra óptica.",
      "Enquanto a Coprel Telecom atua nas regiões norte e nordeste do RS, a Algar está presente em mais de 350 cidades em 16 estados, criando uma rede complementar de grande alcance.",
      "A tecnologia DWDM (Dense Wavelength Division Multiplexing) permite multiplicar a capacidade de transmissão de uma única fibra óptica, utilizando diferentes comprimentos de onda de luz para transmitir dados simultaneamente.",
      "A parceria garante à Coprel Telecom maior redundância e capacidade de backbone, essenciais para suportar o crescimento acelerado da demanda por dados. Com a expansão da base de assinantes e a adoção de serviços como streaming e teletrabalho, a infraestrutura de backbone precisa acompanhar a evolução."
    ],
    "related": ["tapejara-fibra", "bndes-fust"]
  },
  {
    "id": "bndes-fust",
    "section": "telecom",
    "title": "BNDES aprova R$ 32 milhões do Fust para Coprel Telecom",
    "byline": "Inclusão Digital",
    "img_class": "telecom",
    "img_label": "Inclusão digital no RS",
    "img_url": "https://images.unsplash.com/photo-1523580494863-6f3031224c94?w=800&h=450&fit=crop",
    "lead": "O BNDES aprovou financiamento de R$ 32 milhões para a Coprel Telecom levar banda larga a áreas rurais do RS.",
    "body": [
      "O BNDES aprovou financiamento de R$ 32 milhões para a Coprel Telecom levar banda larga a áreas rurais no Rio Grande do Sul. O projeto prevê a construção de 410 km de rede de fibra óptica para escolas e 82 km de rede de alta capacidade.",
      "O investimento promoverá a expansão dos serviços de internet de alta velocidade para produtores rurais e levará conectividade para mais de 4.700 alunos em escolas rurais.",
      "O Fust (Fundo de Universalização dos Serviços de Telecomunicações) é o principal instrumento de política pública para levar telecomunicações a áreas não atendidas pelo mercado. A aprovação do projeto da Coprel Telecom demonstra o reconhecimento da capacidade técnica e financeira da cooperativa.",
      "As escolas beneficiadas terão acesso a internet de alta velocidade, permitindo o uso de plataformas educacionais digitais, videoconferências e conteúdos multimídia em sala de aula."
    ],
    "related": ["tapejara-fibra", "nao-me-toque"]
  },
  {
    "id": "nao-me-toque",
    "section": "telecom",
    "title": "Universalização da fibra em Não-Me-Toque",
    "byline": "Inclusão Digital",
    "img_class": "telecom",
    "img_label": "Fibra óptica em Não-Me-Toque",
    "img_url": "https://images.unsplash.com/photo-1544197150-b99a580bb7a8?w=800&h=450&fit=crop",
    "lead": "A Coprel Telecom avança na universalização da internet de fibra óptica em Não-Me-Toque, levando conectividade de alta velocidade.",
    "body": [
      "A Coprel Telecom avança na universalização da internet de fibra óptica em Não-Me-Toque, levando conectividade de alta velocidade a toda a área urbana e rural do município.",
      "O projeto de universalização significa que cada endereço do município terá acesso à rede de fibra óptica, eliminando as áreas sem cobertura. A Coprel Telecom utiliza a mesma infraestrutura de postes da rede de energia para agilizar a implantação.",
      "Não-Me-Toque se torna um dos primeiros municípios da região com 100% de cobertura por fibra óptica, posicionando a cidade como referência em conectividade no interior gaúcho."
    ],
    "related": ["tapejara-fibra", "bndes-fust"]
  },
  {
    "id": "watch-tv",
    "section": "telecom",
    "title": "Watch TV: TV por assinatura via fibra",
    "byline": "Novos Serviços",
    "img_class": "telecom",
    "img_label": "Watch TV Coprel Telecom",
    "img_url": "https://images.unsplash.com/photo-1593784991095-a205069470b6?w=800&h=450&fit=crop",
    "lead": "A Coprel Telecom amplia seu portfólio com a Watch TV, serviço de TV por assinatura transmitido pela mesma rede de fibra óptica.",
    "body": [
      "A Coprel Telecom amplia seu portfólio com a Watch TV, serviço de TV por assinatura transmitido pela mesma rede de fibra óptica que entrega internet de alta velocidade. O serviço oferece canais ao vivo e conteúdo sob demanda.",
      "Com a Watch TV, a Coprel Telecom passa a oferecer um pacote completo de serviços de conectividade: internet por fibra, telefonia e TV por assinatura. A integração dos serviços em uma única fatura simplifica a vida do assinante.",
      "O serviço é compatível com smart TVs e pode ser acessado por aplicativo em smartphones e tablets, permitindo que o assinante assista ao conteúdo em qualquer lugar."
    ],
    "related": ["tapejara-fibra", "algar-parceria"]
  },
  {
    "id": "conexao-do-bem",
    "section": "comunidade",
    "featured": True,
    "title": "Conexão do Bem chega à 8ª edição e mobiliza entidades da região",
    "subtitle": "Campanha solidária da Coprel Telecom beneficia entidades assistenciais nas comunidades atendidas",
    "byline": "Responsabilidade Social",
    "img_class": "comunidade",
    "img_label": "Conexão do Bem - 8ª edição",
    "img_url": "https://images.unsplash.com/photo-1559027615-cd4628902d4a?w=800&h=450&fit=crop",
    "lead": "A campanha Conexão do Bem da Coprel Telecom chega à sua 8ª edição, consolidando-se como uma das principais ações solidárias.",
    "body": [
      "A campanha Conexão do Bem da Coprel Telecom chega à sua 8ª edição, consolidando-se como uma das principais ações solidárias da cooperativa. A iniciativa beneficia entidades assistenciais nas comunidades atendidas pela Coprel, mobilizando cooperados e colaboradores em torno de causas sociais.",
      "Desde sua primeira edição em 2020, a campanha já apoiou dezenas de entidades na região norte e nordeste do Rio Grande do Sul, reforçando o princípio cooperativista de interesse pela comunidade.",
      "O funcionamento é simples: a Coprel Telecom destina recursos para entidades assistenciais cadastradas na campanha, que podem utilizá-los em suas ações sociais. A seleção das entidades é feita com critérios transparentes, priorizando organizações com impacto direto na comunidade.",
      "A campanha também tem um componente de engajamento: cooperados e colaboradores participam ativamente na indicação de entidades e na divulgação da iniciativa, fortalecendo o vínculo entre a cooperativa e as comunidades que atende."
    ],
    "related": ["governanca-cooperativa", "flash-black"]
  },
  {
    "id": "governanca-cooperativa",
    "section": "comunidade",
    "title": "Governança participativa: o diferencial cooperativo",
    "byline": "Cooperativismo",
    "img_class": "comunidade",
    "img_label": "Assembleia de cooperados",
    "img_url": "https://images.unsplash.com/photo-1515187029135-18ee286d815b?w=800&h=450&fit=crop",
    "lead": "O modelo de governança da Coprel se destaca pela participação ativa dos cooperados nas decisões estratégicas.",
    "body": [
      "O modelo de governança da Coprel se destaca pela participação ativa dos cooperados nas decisões estratégicas. Mais de 150 casais de conselheiros consultivos, eleitos em seus municípios, se reúnem anualmente em Ibirubá.",
      "A governança cooperativa funciona de forma democrática: cada cooperado tem direito a um voto, independentemente do volume de consumo ou do tamanho de sua propriedade. Esse princípio garante que as decisões reflitam o interesse coletivo.",
      "Os conselheiros consultivos atuam como ponte entre a cooperativa e as comunidades locais, levando demandas e sugestões que ajudam a direcionar os investimentos e prioridades da Coprel."
    ],
    "related": ["conexao-do-bem", "nova-marca"]
  },
  {
    "id": "flash-black",
    "section": "comunidade",
    "title": "Flash Black: promoção especial da Coprel Telecom",
    "byline": "Promoções",
    "img_class": "telecom",
    "img_label": "Flash Black Coprel Telecom",
    "img_url": "https://images.unsplash.com/photo-1607083206869-4c7672e72a8a?w=800&h=450&fit=crop",
    "lead": "A Coprel Telecom encerrou com sucesso a campanha Flash Black, promoção com condições diferenciadas e sorteios.",
    "body": [
      "A Coprel Telecom encerrou com sucesso a campanha Flash Black, promoção especial que ofereceu condições diferenciadas para clientes, com sorteios semanais e benefícios exclusivos.",
      "A campanha contou com sorteios semanais que premiaram clientes com descontos e brindes, além de condições especiais para novos assinantes e upgrades de plano.",
      "O formato de promoção semanal manteve o engajamento dos participantes ao longo de todo o período da campanha, gerando um crescimento expressivo na base de assinantes."
    ],
    "related": ["virada-prime", "conexao-do-bem"]
  },
  {
    "id": "virada-prime",
    "section": "comunidade",
    "title": "Virada Prime: conexão que reúne a família",
    "byline": "Fim de Ano",
    "img_class": "comunidade",
    "img_label": "Virada Prime Coprel",
    "img_url": "https://images.unsplash.com/photo-1467810563316-b5476525c0f9?w=800&h=450&fit=crop",
    "lead": "A Coprel Telecom apresentou a Virada Prime, campanha de fim de ano que reforça a importância da conexão familiar.",
    "body": [
      "A Coprel Telecom apresentou a Virada Prime, campanha de fim de ano que reforça a importância da conexão para reunir quem você ama, com ofertas especiais em planos de internet.",
      "A campanha é emocional e prática ao mesmo tempo: enquanto a mensagem central fala sobre estar conectado com as pessoas que importam, as ofertas concretas incluem upgrades de velocidade e condições especiais para combos de serviços.",
      "A Virada Prime se alinha com a temporada de festas, quando a demanda por dados e velocidade aumenta significativamente com chamadas de vídeo, streaming e compartilhamento de fotos e vídeos em família."
    ],
    "related": ["flash-black", "watch-tv"]
  },
  {
    "id": "intercooperacao-cerfox",
    "section": "comunidade",
    "title": "Intercooperação com Cerfox fortalece serviços no interior",
    "byline": "Parcerias",
    "img_class": "comunidade",
    "img_label": "Intercooperação Coprel e Cerfox",
    "img_url": "https://images.unsplash.com/photo-1582213782179-e0d53f98f2ca?w=800&h=450&fit=crop",
    "lead": "A Coprel firmou acordo de intercooperação com a Cerfox, ampliando o alcance dos serviços de telecomunicações.",
    "body": [
      "A Coprel firmou acordo de intercooperação com a Cerfox, ampliando o alcance dos serviços de telecomunicações em comunidades rurais. A parceria exemplifica como o sistema cooperativo pode unir forças para beneficiar seus associados.",
      "A intercooperação permite que áreas atendidas pela Cerfox tenham acesso aos serviços de telecomunicações da Coprel Telecom, e vice-versa, criando uma rede mais ampla e eficiente no interior do Rio Grande do Sul.",
      "O sexto princípio cooperativista, a intercooperação, é levado à prática nessa parceria: duas cooperativas unindo esforços para oferecer melhores serviços aos seus cooperados."
    ],
    "related": ["conexao-do-bem", "cooperativas-infraestrutura"]
  },
  {
    "id": "power-bi",
    "section": "inovacao",
    "featured": True,
    "title": "Coprel integra dados com Power BI e Fabric da Microsoft",
    "subtitle": "Projeto realizado pela White Cube transforma cultura de dados da cooperativa, com acesso para mais de 180 colaboradores",
    "byline": "Transformação Digital",
    "img_class": "inovacao",
    "img_label": "Power BI na Coprel",
    "img_url": "https://images.unsplash.com/photo-1551288049-bebda4e38f71?w=800&h=450&fit=crop",
    "lead": "A Coprel adotou as soluções Power BI e Fabric da Microsoft, transformando a forma como analisa seus dados operacionais.",
    "body": [
      "A Coprel adotou as soluções Power BI e Fabric da Microsoft, em projeto realizado pela White Cube. A implementação transformou a forma como a cooperativa analisa seus dados operacionais.",
      "\"O cenário anterior limitava a precisão das análises ao exigir bastante tempo para geração de relatórios\", explica Giani Carine, coordenadora de Processos e Sistemas da Coprel. Agora, o Power BI é utilizado em todas as áreas e pode ser acessado por mais de 180 colaboradores.",
      "A cooperativa obtém insights a partir de dados estruturados como faturamento, consumo de energia, informações cadastrais, vendas e tempo de chamadas. Treinamentos do Power BI foram promovidos para fortalecer a cultura de dados.",
      "A implementação do Microsoft Fabric como plataforma unificada de dados permite integrar diferentes fontes de informação em um único ambiente, facilitando análises cruzadas e a construção de dashboards mais completos.",
      "O investimento em cultura de dados vai além da tecnologia: a Coprel promoveu capacitações para que colaboradores de todas as áreas possam criar seus próprios relatórios, democratizando o acesso à informação dentro da cooperativa."
    ],
    "related": ["linka-sap", "transicao-energetica"]
  },
  {
    "id": "linka-sap",
    "section": "inovacao",
    "title": "Projeto LINKA: a transformação digital da Coprel com SAP",
    "byline": "Gestão Empresarial",
    "img_class": "inovacao",
    "img_label": "Projeto LINKA",
    "img_url": "https://images.unsplash.com/photo-1460925895917-afdab827c52f?w=800&h=450&fit=crop",
    "lead": "A Coprel inicia o LINKA, projeto de implementação do ERP SAP S/4HANA, marcando nova fase de operação.",
    "body": [
      "A Coprel inicia oficialmente o LINKA, projeto de implementação do ERP SAP S/4HANA. O movimento estratégico marca uma nova fase de operação, buscando maior integração entre áreas e modernização de processos.",
      "A iniciativa se soma a um cenário em que diversas cooperativas gaúchas estão modernizando seus sistemas de gestão.",
      "O SAP S/4HANA é considerado o estado da arte em sistemas integrados de gestão empresarial, e sua implementação na Coprel é um dos maiores projetos de tecnologia da história da cooperativa.",
      "O nome LINKA simboliza a conexão entre áreas, processos e pessoas que o novo sistema proporcionará. A implementação inclui pesquisas de percepção entre os colaboradores para garantir que a gestão da mudança seja efetiva."
    ],
    "related": ["power-bi", "nova-marca"]
  },
  {
    "id": "coprel-evento-infra",
    "section": "inovacao",
    "title": "Coprel apresenta solução inovadora em evento de infraestrutura",
    "byline": "Eventos do Setor",
    "img_class": "inovacao",
    "img_label": "Evento de infraestrutura",
    "img_url": "https://images.unsplash.com/photo-1540575467063-178a50c2df87?w=800&h=450&fit=crop",
    "lead": "A Coprel marcou presença em um dos principais eventos de infraestrutura de internet, apresentando solução própria.",
    "body": [
      "A Coprel marcou presença em um dos principais eventos brasileiros de infraestrutura de internet, apresentando uma solução inovadora desenvolvida pela cooperativa. A participação reforça o posicionamento como referência em tecnologia.",
      "A solução apresentada envolve a aplicação de tecnologias de automação e monitoramento remoto que melhoram a eficiência operacional da rede de distribuição de energia, integrando dados de consumo com informações da rede de telecomunicações.",
      "A participação em eventos do setor permite à Coprel compartilhar conhecimento com outros provedores e cooperativas, além de identificar tendências e novas tecnologias que podem ser aplicadas em benefício dos cooperados."
    ],
    "related": ["power-bi", "linka-sap"]
  },
  {
    "id": "dicas-seguranca",
    "section": "comunidade",
    "title": "Proteja seu celular: dicas de segurança digital",
    "byline": "Tecnologia e Segurança",
    "img_class": "inovacao",
    "img_label": "Segurança digital",
    "img_url": "https://images.unsplash.com/photo-1563013544-824ae1b704d3?w=800&h=450&fit=crop",
    "lead": "Mantenha o sistema atualizado, use senha forte e biometria, e ative a verificação em duas etapas.",
    "body": [
      "A segurança digital é fundamental em um mundo cada vez mais conectado. Confira dicas essenciais para proteger seu celular e seus dados pessoais:",
      "Mantenha o sistema operacional sempre atualizado. As atualizações corrigem falhas de segurança que podem ser exploradas por criminosos.",
      "Use senha forte e biometria para desbloquear o aparelho. Evite senhas óbvias como datas de aniversário ou sequências numéricas.",
      "Ative a verificação em duas etapas em todos os aplicativos que oferecem essa opção, especialmente WhatsApp, e-mail e redes sociais.",
      "Não clique em links recebidos de desconhecidos por SMS, WhatsApp ou e-mail. Golpes de phishing são a principal porta de entrada para fraudes digitais.",
      "Anote o número IMEI do seu aparelho (digite *#06# para consultar). Em caso de perda ou roubo, esse número permite o bloqueio do equipamento junto à operadora."
    ],
    "related": ["watch-tv", "power-bi"]
  },
]

# Build article lookup
ART_BY_ID = {a["id"]: a for a in ARTICLES}
ART_BY_SECTION = {}
for a in ARTICLES:
    ART_BY_SECTION.setdefault(a["section"], []).append(a)

SECTIONS = [
    ("capa", "Capa"),
    ("energia", "Energia"),
    ("telecom", "Telecom"),
    ("comunidade", "Comunidade"),
    ("inovacao", "Inovação"),
    ("cruzadas", "Cruzadas"),
]

# ── SVG ILLUSTRATIONS ──────────────────────────────────────────
SVG_ILLUST = {
  "energia": '<svg viewBox="0 0 600 100" xmlns="http://www.w3.org/2000/svg"><defs><linearGradient id="eg" x1="0" y1="0" x2="1" y2="1"><stop offset="0%" stop-color="#1B1464" stop-opacity=".1"/><stop offset="100%" stop-color="#C5E505" stop-opacity=".12"/></linearGradient></defs><rect width="600" height="100" fill="url(#eg)" rx="6"/><g transform="translate(30,15)" fill="none" stroke="#1B1464" stroke-width="2" opacity=".5"><circle cx="35" cy="35" r="25"/><path d="M35 12v46M12 35h46" stroke-width="2"/><path d="M35 8l3 7h-6z" fill="#C5E505" stroke="none"/></g><g transform="translate(140,20)" fill="none" stroke="#1B1464" stroke-width="1.5" opacity=".4"><path d="M0 60L15 25 30 45 50 10 70 35 90 5" stroke-width="2"/><circle cx="50" cy="10" r="10" fill="#C5E505" fill-opacity=".2" stroke="none"/></g><text x="300" y="45" font-family="Playfair Display,serif" font-size="13" fill="#1B1464" opacity=".4" font-weight="700">Energia que transforma</text><text x="300" y="65" font-family="Montserrat,sans-serif" font-size="9" fill="#666" opacity=".45">Cooperativismo em geração e distribuição</text></svg>',
  "telecom": '<svg viewBox="0 0 600 100" xmlns="http://www.w3.org/2000/svg"><defs><linearGradient id="tg" x1="0" y1="0" x2="1" y2="1"><stop offset="0%" stop-color="#0d0b3e" stop-opacity=".1"/><stop offset="100%" stop-color="#00b4d8" stop-opacity=".1"/></linearGradient></defs><rect width="600" height="100" fill="url(#tg)" rx="6"/><g transform="translate(30,10)" fill="none" stroke="#1B1464" stroke-width="1.8" opacity=".45"><path d="M35 70V25"/><path d="M15 25h40" stroke-width="2"/><path d="M20 25l15-18 15 18" fill="#00b4d8" fill-opacity=".2"/><circle cx="35" cy="10" r="4" fill="#C5E505"/></g><g transform="translate(170,15)" fill="none" stroke="#00b4d8" stroke-width="1.5" opacity=".35"><path d="M0 35Q25 0 50 35T100 35" stroke-width="2"/><path d="M0 50Q25 15 50 50T100 50"/><path d="M0 65Q25 30 50 65T100 65" stroke-width="1"/></g><text x="330" y="45" font-family="Playfair Display,serif" font-size="13" fill="#1B1464" opacity=".4" font-weight="700">Fibra que conecta</text><text x="330" y="65" font-family="Montserrat,sans-serif" font-size="9" fill="#666" opacity=".45">Internet de alta velocidade para todos</text></svg>',
  "comunidade": '<svg viewBox="0 0 600 100" xmlns="http://www.w3.org/2000/svg"><defs><linearGradient id="cmg" x1="0" y1="0" x2="1" y2="1"><stop offset="0%" stop-color="#1B1464" stop-opacity=".08"/><stop offset="100%" stop-color="#C5E505" stop-opacity=".1"/></linearGradient></defs><rect width="600" height="100" fill="url(#cmg)" rx="6"/><g transform="translate(30,18)" fill="none" stroke="#1B1464" stroke-width="1.8" opacity=".45"><circle cx="25" cy="18" r="10"/><circle cx="25" cy="18" r="5" fill="#C5E505" fill-opacity=".25"/><path d="M12 42Q12 30 25 30Q38 30 38 42"/><circle cx="55" cy="22" r="7"/><path d="M45 42Q45 34 55 34Q65 34 65 42"/></g><g transform="translate(170,20)" fill="none" stroke="#1B1464" stroke-width="1.5" opacity=".35"><circle cx="30" cy="30" r="22" stroke-dasharray="3,3"/><path d="M18 30l8 8 16-16" stroke="#C5E505" stroke-width="2.5"/></g><text x="300" y="45" font-family="Playfair Display,serif" font-size="13" fill="#1B1464" opacity=".4" font-weight="700">Cooperativismo em ação</text><text x="300" y="65" font-family="Montserrat,sans-serif" font-size="9" fill="#666" opacity=".45">Compromisso com a comunidade</text></svg>',
  "inovacao": '<svg viewBox="0 0 600 100" xmlns="http://www.w3.org/2000/svg"><defs><linearGradient id="ivg" x1="0" y1="0" x2="1" y2="1"><stop offset="0%" stop-color="#0a0832" stop-opacity=".08"/><stop offset="100%" stop-color="#00d4aa" stop-opacity=".1"/></linearGradient></defs><rect width="600" height="100" fill="url(#ivg)" rx="6"/><g transform="translate(30,15)" fill="none" stroke="#1B1464" stroke-width="1.8" opacity=".45"><rect x="5" y="5" width="55" height="40" rx="4"/><line x1="5" y1="45" x2="60" y2="45"/><rect x="18" y="48" width="28" height="5" rx="2"/><circle cx="32" cy="25" r="8" fill="#00d4aa" fill-opacity=".2"/><path d="M28 25l3 3 6-6" stroke="#00d4aa" stroke-width="2"/></g><g transform="translate(150,10)" fill="none" stroke="#1B1464" stroke-width="1.5" opacity=".35"><path d="M0 65L12 40 25 52 42 18 58 35 75 5" stroke="#00d4aa" stroke-width="2"/></g><text x="300" y="45" font-family="Playfair Display,serif" font-size="13" fill="#1B1464" opacity=".4" font-weight="700">Transformação digital</text><text x="300" y="65" font-family="Montserrat,sans-serif" font-size="9" fill="#666" opacity=".45">Dados, IA e conectividade inteligente</text></svg>',
}

# ── CSS ────────────────────────────────────────────────────────
CSS = r"""
*,*::before,*::after{box-sizing:border-box;margin:0;padding:0}
:root{
  --navy:#1B1464;--lime:#C5E505;--paper:#fff;--ink:#1a1a1a;
  --bg:#fff;--rule:#ddd;--link:#1B1464;
  --serif:'Playfair Display',Georgia,serif;
  --body:'Libre Baskerville',Georgia,serif;
  --sans:'Montserrat',Arial,sans-serif;
}
html{font-size:16px;scroll-behavior:smooth}
body{background:var(--bg);color:var(--ink);font-family:var(--body);line-height:1.65;-webkit-font-smoothing:antialiased;margin:0}
.accent-bar{height:5px;background:linear-gradient(90deg,var(--navy) 60%,var(--lime) 60%)}
.newspaper{max-width:100%;margin:0 auto;background:var(--paper)}
.masthead{padding:1.2rem 2rem;text-align:center;border-bottom:3px double var(--navy);max-width:1200px;margin:0 auto}
.masthead-top{display:flex;align-items:center;justify-content:center;gap:1rem;flex-wrap:wrap}
.logo-pill{background:var(--navy);border-radius:10px;padding:8px 12px;display:inline-flex;align-items:center}
.logo-pill img{height:52px;width:auto}
.masthead h1{font-family:var(--serif);font-size:2.8rem;font-weight:900;color:var(--navy);letter-spacing:.04em;line-height:1.1}
.masthead-sub{font-family:var(--sans);font-size:.7rem;color:#666;letter-spacing:.15em;text-transform:uppercase;margin-top:.3rem}
.masthead-rule{height:2px;background:var(--navy);margin:.6rem 0}
.masthead-meta{display:flex;justify-content:space-between;align-items:center;font-family:var(--sans);font-size:.72rem;color:#555;flex-wrap:wrap;gap:.3rem}
.masthead-meta .edition{font-weight:700;color:var(--navy)}
.nav-bar{display:flex;overflow-x:auto;-webkit-overflow-scrolling:touch;border-bottom:2px solid var(--navy);background:var(--paper);position:sticky;top:0;z-index:50;scrollbar-width:none}
.nav-bar::-webkit-scrollbar{display:none}
.nav-bar button{flex:0 0 auto;padding:.7rem 1.2rem;font-family:var(--sans);font-size:.72rem;font-weight:600;text-transform:uppercase;letter-spacing:.1em;border:none;background:transparent;color:#555;cursor:pointer;transition:all .2s;border-bottom:3px solid transparent;white-space:nowrap}
.nav-bar button:hover{color:var(--navy);background:rgba(27,20,100,.04)}
.nav-bar button.active{color:var(--navy);border-bottom-color:var(--lime);background:rgba(197,229,5,.08)}
.page{display:none;padding:1.5rem 2rem 2rem;max-width:1200px;margin:0 auto;animation:fadeIn .3s ease}
.page.active{display:block}
@keyframes fadeIn{from{opacity:0;transform:translateY(6px)}to{opacity:1;transform:none}}
h2.section-title{font-family:var(--serif);font-size:1.9rem;font-weight:900;color:var(--navy);line-height:1.15;margin-bottom:.4rem}
h3.article-title{font-family:var(--serif);font-size:1.3rem;font-weight:800;color:var(--ink);line-height:1.2;margin-bottom:.3rem}
h4.sub-title{font-family:var(--sans);font-size:.85rem;font-weight:600;color:var(--navy);text-transform:uppercase;letter-spacing:.08em;margin-bottom:.5rem;padding-bottom:.3rem;border-bottom:1px solid var(--rule)}
.byline{font-family:var(--sans);font-size:.68rem;color:#888;margin-bottom:.6rem}
.article-body{font-size:.92rem;line-height:1.72;text-align:justify;hyphens:auto}
.article-body p{margin-bottom:.8rem}
.drop-cap::first-letter{float:left;font-family:var(--serif);font-size:3.4rem;font-weight:900;color:var(--navy);line-height:.82;padding-right:.12em;margin-top:.06em}
.cols-2{columns:2;column-gap:1.8rem;column-rule:1px solid var(--rule)}
.cols-3{columns:3;column-gap:1.5rem;column-rule:1px solid var(--rule)}
.lead-story{margin-bottom:1.5rem;padding-bottom:1.2rem;border-bottom:2px solid var(--navy)}
.lead-story h2,.lead-story h3{font-size:2rem;margin-bottom:.3rem}
.lead-subtitle{font-family:var(--sans);font-size:.88rem;color:#555;margin-bottom:.8rem;line-height:1.4}
.grid-2{display:grid;grid-template-columns:1fr 1fr;gap:1.5rem}
.grid-3{display:grid;grid-template-columns:1fr 1fr 1fr;gap:1.3rem}
.grid-23{display:grid;grid-template-columns:2fr 1fr;gap:1.5rem}
.article-card{padding-bottom:1rem;border-bottom:1px solid var(--rule);margin-bottom:1rem}
.article-card:last-child{border-bottom:none}
.sidebar{border-left:2px solid var(--navy);padding-left:1.2rem}
.sidebar-item{padding:.6rem 0;border-bottom:1px dotted var(--rule)}
.sidebar-item:last-child{border-bottom:none}
.sidebar-item h4{font-family:var(--serif);font-size:.95rem;font-weight:700;color:var(--ink);margin-bottom:.2rem;line-height:1.25}
.sidebar-item p{font-size:.8rem;color:#555;line-height:1.5}
.info-box{background:rgba(27,20,100,.04);border-left:4px solid var(--lime);padding:1rem 1.2rem;margin:1rem 0;border-radius:0 6px 6px 0}
.info-box h4{font-family:var(--sans);font-size:.78rem;font-weight:700;color:var(--navy);text-transform:uppercase;letter-spacing:.08em;margin-bottom:.4rem}
.info-box p,.info-box li{font-size:.82rem;line-height:1.55;color:#333}
.info-box ul{padding-left:1.2rem;margin-top:.3rem}
.info-box li{margin-bottom:.2rem}
.pull-quote{border-top:2px solid var(--navy);border-bottom:2px solid var(--navy);padding:1rem 0;margin:1.2rem 0;text-align:center}
.pull-quote p{font-family:var(--serif);font-size:1.1rem;font-style:italic;color:var(--navy);line-height:1.4}
.pull-quote cite{font-family:var(--sans);font-size:.7rem;color:#888;font-style:normal;display:block;margin-top:.4rem}
.section-illust{display:flex;align-items:center;justify-content:center;margin-bottom:1rem;border-radius:6px;overflow:hidden}
.section-illust svg{max-width:100%;height:auto}
.img-placeholder{width:100%;aspect-ratio:16/9;border-radius:6px;display:flex;align-items:center;justify-content:center;font-family:var(--sans);font-size:.7rem;color:#888;overflow:hidden;position:relative}
.img-placeholder.energia{background:linear-gradient(135deg,#1B1464 0%,#2d2399 40%,#C5E505 100%)}
.img-placeholder.telecom{background:linear-gradient(135deg,#0d0b3e 0%,#1B1464 50%,#00b4d8 100%)}
.img-placeholder.comunidade{background:linear-gradient(135deg,#1B1464 0%,#4a3fb5 50%,#C5E505 100%)}
.img-placeholder.inovacao{background:linear-gradient(135deg,#0a0832 0%,#1B1464 40%,#00d4aa 100%)}
.img-placeholder svg{position:absolute;top:0;left:0;width:100%;height:100%;z-index:0}
.img-placeholder span{color:rgba(255,255,255,.95);font-size:.85rem;font-weight:600;text-shadow:0 1px 6px rgba(0,0,0,.6);z-index:1;text-align:center;padding:.4rem .8rem;position:relative;background:rgba(0,0,0,.4);border-radius:4px;backdrop-filter:blur(2px)}
/* Preview cards */
.preview-card{cursor:pointer;padding:1rem;border:1px solid var(--rule);border-radius:8px;margin-bottom:1rem;transition:all .2s;background:var(--paper)}
.preview-card:hover{border-color:var(--navy);box-shadow:0 2px 12px rgba(27,20,100,.1);transform:translateY(-2px)}
.preview-card .preview-img{width:100%;aspect-ratio:16/9;border-radius:6px;overflow:hidden;margin-bottom:.8rem}
.preview-card .preview-lead{font-size:.85rem;color:#555;line-height:1.55;margin-bottom:.6rem}
.preview-card .read-more{font-family:var(--sans);font-size:.72rem;font-weight:600;color:var(--navy);text-transform:uppercase;letter-spacing:.08em;display:inline-flex;align-items:center;gap:.3rem}
.preview-card .read-more::after{content:'→'}
.preview-card:hover .read-more{color:var(--lime)}
/* Featured preview (larger) */
.preview-featured{cursor:pointer;margin-bottom:1.5rem;padding-bottom:1.5rem;border-bottom:2px solid var(--navy);transition:opacity .15s}
.preview-featured:hover{opacity:.9}
.preview-featured .preview-img{width:100%;aspect-ratio:21/9;border-radius:6px;overflow:hidden;margin-bottom:1rem}
.preview-featured .preview-lead{font-size:.95rem;color:#444;line-height:1.6;margin-bottom:.6rem;columns:2;column-gap:1.5rem;column-rule:1px solid var(--rule)}
.preview-featured .read-more{font-family:var(--sans);font-size:.75rem;font-weight:600;color:var(--navy);text-transform:uppercase;letter-spacing:.08em;display:inline-flex;align-items:center;gap:.3rem}
.preview-featured .read-more::after{content:'→'}
/* Full article page */
.article-full{display:none;padding:1.5rem 2rem 2rem;max-width:1200px;margin:0 auto;animation:fadeIn .3s ease}
.article-full.active{display:block}
.article-full .back-btn{font-family:var(--sans);font-size:.72rem;font-weight:600;color:var(--navy);text-transform:uppercase;letter-spacing:.08em;cursor:pointer;border:1px solid var(--navy);background:transparent;padding:.4rem 1rem;border-radius:4px;margin-bottom:1.2rem;display:inline-flex;align-items:center;gap:.4rem;transition:all .15s}
.article-full .back-btn:hover{background:var(--navy);color:#fff}
.article-full .back-btn::before{content:'←'}
.article-full .article-hero{width:100%;aspect-ratio:21/9;border-radius:8px;overflow:hidden;margin-bottom:1.5rem}
.article-full .full-body{font-size:.95rem;line-height:1.75;text-align:justify;hyphens:auto;max-width:750px}
.article-full .full-body p{margin-bottom:1rem}
.article-full .full-body p:first-child::first-letter{float:left;font-family:var(--serif);font-size:3.6rem;font-weight:900;color:var(--navy);line-height:.82;padding-right:.12em;margin-top:.06em}
.article-full h2{font-family:var(--serif);font-size:2.2rem;font-weight:900;color:var(--navy);line-height:1.15;margin-bottom:.4rem}
.article-full .lead-subtitle{font-size:.92rem;margin-bottom:.6rem}
.related-articles{margin-top:2rem;padding-top:1.5rem;border-top:2px solid var(--navy)}
.related-articles h4{font-family:var(--sans);font-size:.78rem;font-weight:700;color:var(--navy);text-transform:uppercase;letter-spacing:.08em;margin-bottom:1rem}
.related-grid{display:grid;grid-template-columns:repeat(3,1fr);gap:1rem}
.related-card{cursor:pointer;padding:.8rem;border:1px solid var(--rule);border-radius:6px;transition:all .15s}
.related-card:hover{border-color:var(--navy);box-shadow:0 1px 8px rgba(27,20,100,.08)}
.related-card h5{font-family:var(--serif);font-size:.88rem;font-weight:700;color:var(--ink);line-height:1.25;margin-bottom:.3rem}
.related-card .byline{font-size:.62rem;margin-bottom:0}
/* Crossword */
.cw-wrap{max-width:520px;margin:0 auto}
.cw-grid-scroll{width:100%;overflow-x:auto;-webkit-overflow-scrolling:touch;padding-bottom:.5rem}
#cw-grid{display:inline-grid;gap:1px;background:var(--navy);border:2px solid var(--navy);margin-bottom:1rem}
.cw-cell{width:28px;height:28px;position:relative;background:#fff;min-width:0}
.cw-cell.black{background:var(--navy)}
.cw-cell input{width:100%;height:100%;border:none;text-align:center;font-family:var(--sans);font-size:.75rem;font-weight:700;text-transform:uppercase;background:transparent;color:var(--ink);outline:none;padding:0;-webkit-appearance:none;border-radius:0}
.cw-cell input:focus{background:rgba(197,229,5,.3)}
.cw-cell .cw-num{position:absolute;top:1px;left:2px;font-size:.45rem;font-weight:700;color:var(--navy);pointer-events:none;z-index:1;line-height:1}
.cw-cell.highlight{background:rgba(197,229,5,.18)}
.cw-cell.active-cell{background:rgba(197,229,5,.45)}
.cw-cell.correct input{color:#2a7d2a}
.cw-cell.wrong input{color:#c33}
.cw-clues{columns:2;column-gap:1.5rem;font-size:.8rem;line-height:1.5}
.cw-clues h4{font-family:var(--sans);font-size:.72rem;font-weight:700;color:var(--navy);text-transform:uppercase;letter-spacing:.1em;margin:.8rem 0 .3rem;break-after:avoid}
.cw-clues li{margin-bottom:.2rem;cursor:pointer;padding:2px 4px;border-radius:3px;list-style-position:inside}
.cw-clues li:hover{background:rgba(27,20,100,.06)}
.cw-btns{display:flex;flex-wrap:wrap;gap:.5rem;margin-top:.8rem;margin-bottom:1rem}
.cw-btns button{font-family:var(--sans);font-size:.7rem;font-weight:600;padding:.4rem .9rem;border:1px solid var(--navy);background:transparent;color:var(--navy);border-radius:4px;cursor:pointer;transition:all .15s}
.cw-btns button:hover{background:var(--navy);color:#fff}
.newspaper-footer{background:var(--navy);color:#ddd;padding:1.5rem 2rem;font-family:var(--sans);font-size:.72rem;text-align:center;line-height:1.6;width:100%}
.newspaper-footer a{color:var(--lime);text-decoration:none}
.newspaper-footer .footer-brand{font-size:1rem;font-weight:700;color:#fff;margin-bottom:.3rem}
.dark-toggle{position:fixed;bottom:1rem;right:1rem;width:40px;height:40px;border-radius:50%;border:2px solid var(--navy);background:var(--paper);color:var(--navy);font-size:1.1rem;cursor:pointer;z-index:99;display:flex;align-items:center;justify-content:center;box-shadow:0 2px 8px rgba(0,0,0,.15);transition:all .2s}
.dark-toggle:hover{background:var(--navy);color:var(--lime)}
/* Dark mode */
body.dark{--paper:#1e1e1e;--bg:#141414;--ink:#d9d4c8;--rule:#333;--link:#a0c4ff}
body.dark .newspaper{background:var(--paper)}
body.dark .masthead h1{color:#ccc}
body.dark .masthead{border-bottom-color:#444}
body.dark .masthead-meta{color:#888}
body.dark .masthead-meta .edition{color:var(--lime)}
body.dark .masthead-sub{color:#888}
body.dark .masthead-rule{background:#444}
body.dark .nav-bar{border-bottom-color:#333;background:var(--paper)}
body.dark .nav-bar button{color:#999}
body.dark .nav-bar button.active{color:var(--lime);background:rgba(197,229,5,.06)}
body.dark h2.section-title{color:#ccc}
body.dark h3.article-title{color:#d9d4c8}
body.dark h4.sub-title{color:var(--lime);border-bottom-color:#444}
body.dark .byline{color:#777}
body.dark .article-body{color:#c5c0b5}
body.dark .lead-subtitle{color:#999}
body.dark .info-box{background:rgba(255,255,255,.04);border-left-color:var(--lime)}
body.dark .info-box h4{color:var(--lime)}
body.dark .info-box p,body.dark .info-box li{color:#bbb}
body.dark .sidebar-item h4{color:#ccc}
body.dark .sidebar-item p{color:#999}
body.dark .pull-quote p{color:var(--lime)}
body.dark .pull-quote cite{color:#aaa}
body.dark .pull-quote{border-color:#555}
body.dark .cw-cell input{color:#d9d4c8}
body.dark .cw-cell .cw-num{color:var(--lime)}
body.dark .cw-btns button{border-color:var(--lime);color:var(--lime)}
body.dark .cw-btns button:hover{background:var(--lime);color:var(--navy)}
body.dark .accent-bar{opacity:.7}
body.dark .section-illust{opacity:.7}
body.dark .img-placeholder{opacity:.85}
body.dark .dark-toggle{border-color:#666;background:var(--paper);color:var(--lime)}
body.dark .preview-card{border-color:#444;background:var(--paper)}
body.dark .preview-card:hover{border-color:var(--lime);box-shadow:0 2px 12px rgba(197,229,5,.08)}
body.dark .preview-card .preview-lead{color:#999}
body.dark .preview-card .read-more{color:var(--lime)}
body.dark .preview-featured .preview-lead{color:#999}
body.dark .preview-featured .read-more{color:var(--lime)}
body.dark .preview-featured{border-bottom-color:#444}
body.dark .article-full .back-btn{border-color:var(--lime);color:var(--lime)}
body.dark .article-full .back-btn:hover{background:var(--lime);color:var(--navy)}
body.dark .article-full .full-body{color:#c5c0b5}
body.dark .article-full .full-body p:first-child::first-letter{color:var(--lime)}
body.dark .article-full h2{color:#ccc}
body.dark .related-articles{border-top-color:#444}
body.dark .related-articles h4{color:var(--lime)}
body.dark .related-card{border-color:#444}
body.dark .related-card:hover{border-color:var(--lime)}
body.dark .related-card h5{color:#ccc}
@media(max-width:768px){
  .masthead{padding:1rem}
  .masthead h1{font-size:1.8rem}
  .page,.article-full{padding:1rem}
  .cols-2,.cols-3{columns:1}
  .grid-2,.grid-3,.grid-23{grid-template-columns:1fr}
  .related-grid{grid-template-columns:1fr}
  .sidebar{border-left:none;padding-left:0;border-top:2px solid var(--navy);padding-top:1rem;margin-top:1rem}
  .lead-story h2,.lead-story h3{font-size:1.5rem}
  .cw-cell{width:24px;height:24px}
  .cw-cell input{font-size:.65rem}
  .cw-cell .cw-num{font-size:.4rem}
  .cw-clues{columns:1}
  .pull-quote p{font-size:.95rem}
  .drop-cap::first-letter{font-size:2.6rem}
  h2.section-title{font-size:1.5rem}
  .preview-featured .preview-lead{columns:1}
  .preview-featured .preview-img{aspect-ratio:16/9}
  .article-full .article-hero{aspect-ratio:16/9}
  .article-full h2{font-size:1.6rem}
}
@media(max-width:480px){
  .masthead h1{font-size:1.4rem}
  .masthead-meta{flex-direction:column;text-align:center}
  .cw-cell{width:20px;height:20px}
  .cw-cell input{font-size:.55rem}
  .cw-cell .cw-num{font-size:.35rem}
  .cw-wrap{max-width:100%}
}
"""

# ── HTML GENERATORS ────────────────────────────────────────────

def img_placeholder(cls, label, url=None, art_id=None):
    theme = ARTICLE_SVG_MAP.get(art_id, cls)
    illustration = svg_art(theme, label)
    return f'<div class="img-placeholder {cls}">{illustration}<span>{label}</span></div>'

def build_preview_featured(art):
    img = img_placeholder(art.get("img_class","energia"), art.get("img_label",""), art.get("img_url"), art.get("id"))
    sub = f'<div class="lead-subtitle">{art.get("subtitle","")}</div>' if art.get("subtitle") else ""
    return f'''<div class="preview-featured" onclick="openArticle('{art['id']}')">
      <h2 class="section-title">{art['title']}</h2>
      {sub}
      <div class="byline">{art['byline']}</div>
      <div class="preview-img">{img}</div>
      <div class="preview-lead"><p>{art['lead']}</p></div>
      <span class="read-more">Leia a matéria completa</span>
    </div>'''

def build_preview_card(art):
    img = img_placeholder(art.get("img_class","energia"), art.get("img_label",""), art.get("img_url"), art.get("id"))
    return f'''<div class="preview-card" onclick="openArticle('{art['id']}')">
      <div class="preview-img">{img}</div>
      <h3 class="article-title">{art['title']}</h3>
      <div class="byline">{art['byline']}</div>
      <div class="preview-lead">{art['lead']}</div>
      <span class="read-more">Leia mais</span>
    </div>'''

def build_full_article(art):
    img = img_placeholder(art.get("img_class","energia"), art.get("img_label",""), art.get("img_url"), art.get("id"))
    sub = f'<div class="lead-subtitle">{art.get("subtitle","")}</div>' if art.get("subtitle") else ""
    paras = "".join(f"<p>{p}</p>" for p in art["body"])
    section_name = dict(SECTIONS).get(art["section"], art["section"])

    # Related articles
    related_html = ""
    if art.get("related"):
        cards = []
        for rid in art["related"][:3]:
            rart = ART_BY_ID.get(rid)
            if rart:
                cards.append(f'''<div class="related-card" onclick="openArticle('{rid}')">
                  <h5>{rart['title']}</h5>
                  <div class="byline">{rart['byline']}</div>
                </div>''')
        if cards:
            related_html = f'''<div class="related-articles">
              <h4>Leia também</h4>
              <div class="related-grid">{''.join(cards)}</div>
            </div>'''

    return f'''<div class="article-full" id="article-{art['id']}">
      <button class="back-btn" onclick="closeArticle('{art['section']}')">Voltar para {section_name}</button>
      <h2>{art['title']}</h2>
      {sub}
      <div class="byline">{art['byline']}</div>
      <div class="article-hero">{img}</div>
      <div class="full-body">{paras}</div>
      {related_html}
    </div>'''

def build_section_capa():
    arts = ART_BY_SECTION.get("capa", [])
    featured = [a for a in arts if a.get("featured")]
    others = [a for a in arts if not a.get("featured")]

    featured_html = build_preview_featured(featured[0]) if featured else ""
    cards_html = "".join(build_preview_card(a) for a in others)

    sidebar_items = [
        ("LINKA: Coprel inicia implementação do SAP", "O projeto LINKA marca uma nova fase de operação da cooperativa com a implementação do ERP SAP S/4HANA.", "linka-sap"),
        ("Tarifa da Coprel tem redução de 3,06%", "A ANEEL aprovou redução média de 3,06% nas tarifas da Coprel, que atende a 51,3 mil consumidores no RS.", None),
        ("Mateus Stefanello na Jornada de Inovação", "O diretor reforçou o compromisso da Coprel com energia limpa e inovação.", "transicao-energetica"),
        ("Conexão do Bem: 8ª edição", "Campanha solidária da Coprel Telecom beneficia entidades assistenciais.", "conexao-do-bem"),
    ]
    sidebar_html = ""
    for title, desc, link in sidebar_items:
        onclick = f' onclick="openArticle(\'{link}\')" style="cursor:pointer"' if link else ""
        sidebar_html += f'<div class="sidebar-item"{onclick}><h4>{title}</h4><p>{desc}</p></div>'

    return f'''<section class="page active" id="page-capa">
    {featured_html}
    <div class="grid-23">
      <div>{cards_html}</div>
      <div class="sidebar">
        <h4 class="sub-title">Em destaque</h4>
        {sidebar_html}
      </div>
    </div>
  </section>'''

def build_section_content(section_id):
    arts = ART_BY_SECTION.get(section_id, [])
    featured = [a for a in arts if a.get("featured")]
    others = [a for a in arts if not a.get("featured")]
    section_name = dict(SECTIONS).get(section_id, section_id)
    illust = SVG_ILLUST.get(section_id, "")

    featured_html = build_preview_featured(featured[0]) if featured else ""

    cards = "".join(build_preview_card(a) for a in others)
    grid_class = "grid-2" if len(others) <= 4 else "grid-3"

    return f'''<section class="page" id="page-{section_id}">
    <h2 class="section-title">{section_name}</h2>
    <div class="masthead-rule"></div>
    <div class="section-illust">{illust}</div>
    {featured_html}
    <div class="{grid_class}">{cards}</div>
  </section>'''

def build_section_cruzadas():
    return '''<section class="page" id="page-cruzadas">
    <h2 class="section-title">Palavras Cruzadas</h2>
    <div class="masthead-rule"></div>
    <p style="font-size:.85rem;color:#666;margin:.6rem 0 1rem;font-family:var(--sans)">Teste seus conhecimentos sobre energia e telecomunicações! Use as setas para navegar e clique em uma dica para ir à palavra.</p>
    <div class="cw-wrap">
      <div class="cw-grid-scroll">
        <div id="cw-grid"></div>
      </div>
      <div class="cw-btns">
        <button onclick="cwVerify()">Verificar</button>
        <button onclick="cwHint()">Dica</button>
        <button onclick="cwReveal()">Revelar</button>
        <button onclick="cwClear()">Limpar</button>
      </div>
      <div class="cw-clues" id="cw-clues"></div>
    </div>
  </section>'''

# ── JS ─────────────────────────────────────────────────────────
JS = r"""
// Navigation
document.querySelectorAll('.nav-bar button').forEach(btn=>{
  btn.addEventListener('click',()=>{
    // Hide all articles first
    document.querySelectorAll('.article-full').forEach(a=>a.classList.remove('active'));
    document.querySelectorAll('.nav-bar button').forEach(b=>b.classList.remove('active'));
    document.querySelectorAll('.page').forEach(p=>p.classList.remove('active'));
    btn.classList.add('active');
    document.getElementById('page-'+btn.dataset.page).classList.add('active');
    window.scrollTo({top:0,behavior:'smooth'});
  });
});

// Article navigation
function openArticle(id){
  document.querySelectorAll('.page').forEach(p=>p.classList.remove('active'));
  document.querySelectorAll('.article-full').forEach(a=>a.classList.remove('active'));
  var el=document.getElementById('article-'+id);
  if(el){el.classList.add('active');window.scrollTo({top:0,behavior:'smooth'})}
}
function closeArticle(section){
  document.querySelectorAll('.article-full').forEach(a=>a.classList.remove('active'));
  var pg=document.getElementById('page-'+section);
  if(pg){pg.classList.add('active');window.scrollTo({top:0,behavior:'smooth'})}
  // Activate correct nav button
  document.querySelectorAll('.nav-bar button').forEach(b=>{
    b.classList.toggle('active',b.dataset.page===section);
  });
}

// Dark mode
function toggleDark(){
  document.body.classList.toggle('dark');
  var btn=document.querySelector('.dark-toggle');
  btn.innerHTML=document.body.classList.contains('dark')?'&#9728;&#65039;':'&#127769;';
  try{localStorage.setItem('jc-dark',document.body.classList.contains('dark')?'1':'0')}catch(e){}
}
try{if(localStorage.getItem('jc-dark')==='1'){document.body.classList.add('dark');document.querySelector('.dark-toggle').innerHTML='&#9728;&#65039;'}}catch(e){}

// Crossword
var CW=CW_DATA_PLACEHOLDER;
var cwDir='A',cwSel=null;
function cwBuild(){
  var g=document.getElementById('cw-grid');if(!g)return;
  var grid=[];for(var r=0;r<CW.h;r++){grid[r]=[];for(var c=0;c<CW.w;c++)grid[r][c]=null;}
  var nums=[];for(var r=0;r<CW.h;r++){nums[r]=[];for(var c=0;c<CW.w;c++)nums[r][c]=0;}
  CW.items.forEach(function(it){
    var dr=it.d==='D'?1:0,dc=it.d==='A'?1:0;
    for(var i=0;i<it.a.length;i++){var rr=it.r+dr*i,cc=it.c+dc*i;grid[rr][cc]=grid[rr][cc]||it.a[i];}
    nums[it.r][it.c]=nums[it.r][it.c]||it.n;
  });
  var cSize=window.innerWidth<481?20:window.innerWidth<769?24:28;
  g.style.gridTemplateColumns='repeat('+CW.w+','+cSize+'px)';
  var html='';
  for(var r=0;r<CW.h;r++)for(var c=0;c<CW.w;c++){
    if(grid[r][c]){
      html+='<div class="cw-cell" data-r="'+r+'" data-c="'+c+'" data-a="'+grid[r][c]+'">';
      if(nums[r][c])html+='<span class="cw-num">'+nums[r][c]+'</span>';
      html+='<input maxlength="1" data-r="'+r+'" data-c="'+c+'"></div>';
    } else html+='<div class="cw-cell black"></div>';
  }
  g.innerHTML=html;
  var cl=document.getElementById('cw-clues');
  var ac=CW.items.filter(function(i){return i.d==='A'}).sort(function(a,b){return a.n-b.n});
  var dn=CW.items.filter(function(i){return i.d==='D'}).sort(function(a,b){return a.n-b.n});
  var ch='<h4>Horizontais</h4><ol>';
  ac.forEach(function(i){ch+='<li value="'+i.n+'" onclick="cwFocus('+i.r+','+i.c+',\'A\')">'+i.q+'</li>'});
  ch+='</ol><h4>Verticais</h4><ol>';
  dn.forEach(function(i){ch+='<li value="'+i.n+'" onclick="cwFocus('+i.r+','+i.c+',\'D\')">'+i.q+'</li>'});
  ch+='</ol>';
  cl.innerHTML=ch;
  g.querySelectorAll('input').forEach(function(inp){
    inp.addEventListener('focus',function(){cwHighlight(+inp.dataset.r,+inp.dataset.c)});
    inp.addEventListener('input',function(e){
      var v=e.target.value.toUpperCase().replace(/[^A-Z]/g,'');
      e.target.value=v;if(v)cwNext(+inp.dataset.r,+inp.dataset.c);
    });
    inp.addEventListener('keydown',function(e){
      if(e.key==='ArrowRight'){cwDir='A';cwMove(+inp.dataset.r,+inp.dataset.c,0,1)}
      else if(e.key==='ArrowLeft'){cwDir='A';cwMove(+inp.dataset.r,+inp.dataset.c,0,-1)}
      else if(e.key==='ArrowDown'){cwDir='D';cwMove(+inp.dataset.r,+inp.dataset.c,1,0)}
      else if(e.key==='ArrowUp'){cwDir='D';cwMove(+inp.dataset.r,+inp.dataset.c,-1,0)}
      else if(e.key===' '){e.preventDefault();cwDir=cwDir==='A'?'D':'A';cwHighlight(+inp.dataset.r,+inp.dataset.c)}
      else if(e.key==='Backspace'&&!e.target.value){e.preventDefault();cwDir==='A'?cwMove(+inp.dataset.r,+inp.dataset.c,0,-1):cwMove(+inp.dataset.r,+inp.dataset.c,-1,0)}
    });
  });
}
function cwCell(r,c){return document.querySelector('.cw-cell[data-r="'+r+'"][data-c="'+c+'"]')}
function cwInp(r,c){return document.querySelector('input[data-r="'+r+'"][data-c="'+c+'"]')}
function cwFocus(r,c,d){cwDir=d;var i=cwInp(r,c);if(i){i.focus();cwHighlight(r,c)}}
function cwHighlight(r,c){
  document.querySelectorAll('.cw-cell').forEach(function(cl){cl.classList.remove('highlight','active-cell')});
  var cell=cwCell(r,c);if(cell)cell.classList.add('active-cell');
  CW.items.forEach(function(it){
    if(it.d!==cwDir)return;
    var dr=it.d==='D'?1:0,dc=it.d==='A'?1:0;
    var match=false;
    for(var i=0;i<it.a.length;i++){if(it.r+dr*i===r&&it.c+dc*i===c){match=true;break}}
    if(match)for(var i=0;i<it.a.length;i++){var cl=cwCell(it.r+dr*i,it.c+dc*i);if(cl)cl.classList.add('highlight')}
  });
}
function cwNext(r,c){cwDir==='A'?cwMove(r,c,0,1):cwMove(r,c,1,0)}
function cwMove(r,c,dr,dc){var nr=r+dr,nc=c+dc;var i=cwInp(nr,nc);if(i)i.focus()}
function cwVerify(){
  document.querySelectorAll('.cw-cell[data-a]').forEach(function(cl){
    var inp=cl.querySelector('input');if(!inp)return;
    cl.classList.remove('correct','wrong');
    if(!inp.value)return;
    inp.value.toUpperCase()===cl.dataset.a?cl.classList.add('correct'):cl.classList.add('wrong');
  });
}
function cwHint(){
  var empties=[];
  document.querySelectorAll('.cw-cell[data-a]').forEach(function(cl){
    var inp=cl.querySelector('input');if(inp&&!inp.value)empties.push({cl:cl,inp:inp});
  });
  if(empties.length){var pick=empties[Math.floor(Math.random()*empties.length)];pick.inp.value=pick.cl.dataset.a;pick.cl.classList.add('correct')}
}
function cwReveal(){
  document.querySelectorAll('.cw-cell[data-a]').forEach(function(cl){
    var inp=cl.querySelector('input');if(inp){inp.value=cl.dataset.a;cl.classList.remove('wrong');cl.classList.add('correct')}
  });
}
function cwClear(){
  document.querySelectorAll('.cw-cell[data-a]').forEach(function(cl){
    var inp=cl.querySelector('input');if(inp){inp.value='';cl.classList.remove('correct','wrong')}
  });
}
cwBuild();
"""

# ── ASSEMBLE ───────────────────────────────────────────────────
# Build section pages
sections_html = build_section_capa()
for sid, _ in SECTIONS:
    if sid not in ("capa", "cruzadas"):
        sections_html += "\n" + build_section_content(sid)
sections_html += "\n" + build_section_cruzadas()

# Build all full article pages
articles_html = "\n".join(build_full_article(a) for a in ARTICLES)

# Nav buttons
nav_btns = "".join(
    f'<button {"class=\"active\" " if sid=="capa" else ""}data-page="{sid}">{name}</button>'
    for sid, name in SECTIONS
)

js_final = JS.replace("CW_DATA_PLACEHOLDER", cw_json)

html = f"""<!DOCTYPE html>
<html lang="pt-BR">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1.0">
<title>Jornal Coprel</title>
<meta name="description" content="Jornal digital da Coprel - Energia, Telecom e Cooperativismo">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link href="https://fonts.googleapis.com/css2?family=Libre+Baskerville:ital,wght@0,400;0,700;1,400&family=Montserrat:wght@400;500;600;700&family=Playfair+Display:wght@400;700;800;900&display=swap" rel="stylesheet">
<style>{CSS}</style>
</head>
<body>
<div class="accent-bar"></div>
<div class="newspaper">
  <header class="masthead">
    <div class="masthead-top">
      <div class="logo-pill"><img src="{logo_b64}" alt="Coprel"></div>
      <div>
        <h1>JORNAL COPREL</h1>
        <div class="masthead-sub">Energia, Telecom e Cooperativismo em destaque</div>
      </div>
    </div>
    <div class="masthead-rule"></div>
    <div class="masthead-meta">
      <span class="edition">{edition_num}</span>
      <span>{edition_date}</span>
      <span>Ibirubá, RS</span>
      <span>coprel.com.br</span>
    </div>
  </header>
  <nav class="nav-bar" id="nav">{nav_btns}</nav>
  {sections_html}
  {articles_html}
</div>
<footer class="newspaper-footer">
  <div class="footer-brand">Jornal Coprel</div>
  Cooperativa de Energia e Desenvolvimento &bull; Desde 1968<br>
  Ibirubá, RS &bull; <a href="https://www.coprel.com.br" target="_blank">coprel.com.br</a><br>
  <span style="font-size:.6rem;color:#999;margin-top:.5rem;display:block">&copy; 2026 Coprel Cooperativa. Todos os direitos reservados.</span>
</footer>
<button class="dark-toggle" onclick="toggleDark()" title="Alternar modo escuro">&#127769;</button>
<script>{js_final}</script>
</body>
</html>"""

out = HERE / "index.html"
out.write_text(html, encoding="utf-8")
print(f"Built {out.name}: {len(html):,} bytes, {html.count(chr(10))+1} lines")
