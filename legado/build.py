#!/usr/bin/env python3
"""Build script for Informativo Coprel - Digital newspaper faithful to the printed edition."""
import json, pathlib

HERE = pathlib.Path(__file__).parent
logo_b64 = (HERE / "logo_b64.txt").read_text().strip()
cw_json  = (HERE / "cw_data.json").read_text().strip()

NAVY  = "#1B1464"
LIME  = "#C5E505"

edition_date = "Julho / Agosto 2025"
edition_num  = "200"

# ── SECTIONS ──
SECTIONS = [
    ("capa", "Capa"),
    ("energia", "Energia"),
    ("telecom", "Telecom"),
    ("comunidade", "Comunidade"),
    ("cooperativismo", "Cooperativismo"),
    ("cruzadas", "Cruzadas"),
]

# ── ARTICLES ── Real content from Informativo Coprel editions
ARTICLES = [
  {
    "id": "investimentos-100mi",
    "section": "capa",
    "featured": True,
    "title": "Investimentos de R$ 100 milhões no sistema elétrico em 2025",
    "subtitle": "Coprel reforça compromisso com a qualidade e expansão da rede de distribuição de energia elétrica",
    "byline": "Redação Informativo Coprel",
    "lead": "A Coprel destina R$ 100 milhões em investimentos no sistema elétrico em 2025, contemplando ampliação, manutenção e modernização da infraestrutura de distribuição de energia nos mais de 70 municípios da área de atuação.",
    "body": [
      "A Coprel destina R$ 100 milhões em investimentos no sistema elétrico em 2025, contemplando ampliação, manutenção e modernização da infraestrutura de distribuição de energia nos mais de 70 municípios da área de atuação da cooperativa no Rio Grande do Sul.",
      "Os recursos são direcionados para a construção de novas linhas de distribuição, instalação de transformadores, modernização de subestações e reforço da rede elétrica rural e urbana. O objetivo é garantir a qualidade e a confiabilidade do fornecimento de energia para os mais de 60 mil cooperados.",
      "\"Investir na infraestrutura é investir no desenvolvimento das nossas comunidades. Cada quilômetro de rede nova ou modernizada significa mais qualidade de vida para os cooperados\", destaca o presidente da Coprel, Jânio Vital Stefanello.",
      "Entre os projetos prioritários estão a ampliação da capacidade de subestações em municípios com crescimento acelerado da demanda, especialmente nas regiões com expansão do agronegócio e da agroindústria.",
      "A cooperativa também investe na automação da rede, com instalação de equipamentos de telecomando e monitoramento remoto que permitem identificar e resolver interrupções com maior agilidade.",
      "Os investimentos são aprovados pelos cooperados em assembleia geral, seguindo o modelo de governança democrática que é marca registrada do cooperativismo."
    ],
    "quote": {"text": "Investir na infraestrutura é investir no desenvolvimento das nossas comunidades.", "author": "Jânio Vital Stefanello", "role": "Presidente da Coprel"},
    "section_color": None,
    "related": ["pch-jacui", "sandbox-tarifario"],
  },
  {
    "id": "pch-jacui",
    "section": "energia",
    "featured": True,
    "title": "PCH Santo Antônio do Jacuí: nova turbina reforça geração da Coprel",
    "subtitle": "Instalação de turbina na 12ª pequena central hidrelétrica amplia a capacidade de geração própria da cooperativa",
    "byline": "Coprel Geração",
    "lead": "A Coprel avança na instalação da turbina da PCH Santo Antônio do Jacuí, a 12ª pequena central hidrelétrica do parque gerador da cooperativa, ampliando a capacidade de geração própria.",
    "body": [
      "A Coprel avança na instalação da turbina da PCH Santo Antônio do Jacuí, a 12ª pequena central hidrelétrica do parque gerador da cooperativa. O empreendimento representa um passo estratégico na ampliação da capacidade de geração própria.",
      "A PCH está localizada no Rio Jacuí e contribuirá para a diversificação da matriz energética da Coprel, que combina fontes hídricas com investimentos em energias renováveis.",
      "O projeto segue rigorosos padrões ambientais, incluindo programas de compensação ambiental e monitoramento da fauna e flora na região do empreendimento.",
      "Com a conclusão da PCH Santo Antônio do Jacuí, a Coprel fortalece sua posição como uma das maiores geradoras entre as cooperativas de eletrificação do Brasil, com um parque de 12 PCHs em operação."
    ],
    "quote": None,
    "section_color": None,
    "related": ["investimentos-100mi", "sandbox-tarifario"],
  },
  {
    "id": "sandbox-tarifario",
    "section": "energia",
    "title": "Sandbox Tarifário: inovação regulatória no setor elétrico",
    "byline": "Regulação",
    "lead": "A ANEEL aprova projeto-piloto de sandbox tarifário que permite novas abordagens na regulação de tarifas de energia elétrica.",
    "body": [
      "A Agência Nacional de Energia Elétrica (ANEEL) aprovou um projeto-piloto de sandbox tarifário que permite novas abordagens na regulação de tarifas de energia elétrica. A iniciativa abre espaço para que distribuidoras testem modelos inovadores.",
      "O sandbox regulatório é um ambiente controlado onde empresas podem testar inovações que não se enquadram nas normas vigentes, sem comprometer a segurança do sistema.",
      "Para cooperativas como a Coprel, o sandbox representa uma oportunidade de desenvolver soluções tarifárias mais adequadas à realidade dos cooperados, especialmente no meio rural."
    ],
    "quote": None,
    "section_color": None,
    "related": ["investimentos-100mi"],
  },
  {
    "id": "reajuste-aneel",
    "section": "energia",
    "title": "ANEEL aprova reajuste das tarifas de energia",
    "byline": "Tarifas",
    "lead": "A ANEEL homologa o reajuste tarifário anual da Coprel, com impacto moderado para os consumidores da cooperativa.",
    "body": [
      "A Agência Nacional de Energia Elétrica (ANEEL) homologou o reajuste tarifário anual da Coprel. O processo de revisão tarifária avalia os custos de distribuição, encargos setoriais e a parcela de compra de energia.",
      "A Coprel trabalha continuamente para manter suas tarifas entre as mais competitivas do estado, investindo em eficiência operacional e na redução de perdas técnicas e comerciais.",
      "Os cooperados podem acompanhar a composição da tarifa e os investimentos da cooperativa através dos canais de comunicação e das assembleias gerais."
    ],
    "quote": None,
    "section_color": None,
    "related": ["sandbox-tarifario"],
  },
  {
    "id": "credito-direto",
    "section": "energia",
    "title": "Crédito direto com juros acessíveis para cooperados",
    "byline": "Serviços",
    "lead": "A Coprel oferece crédito direto com condições diferenciadas para que cooperados realizem melhorias em suas propriedades.",
    "body": [
      "A Coprel oferece linha de crédito direto com juros acessíveis para que os cooperados realizem melhorias em suas propriedades, especialmente em infraestrutura elétrica e eficiência energética.",
      "O programa facilita a aquisição de equipamentos, adequação de instalações e investimentos em energia solar, com condições de pagamento que cabem no orçamento das famílias rurais e urbanas.",
      "O crédito cooperativo é uma das vantagens de ser associado à Coprel, com taxas de juros mais baixas que as praticadas pelo mercado financeiro tradicional."
    ],
    "quote": None,
    "section_color": None,
    "related": ["investimentos-100mi"],
  },
  {
    "id": "golpistas-alerta",
    "section": "energia",
    "title": "Alerta: golpistas se passando pela Coprel",
    "byline": "Segurança",
    "lead": "A Coprel alerta cooperados sobre golpistas que utilizam o nome da cooperativa para aplicar fraudes por telefone, WhatsApp e redes sociais.",
    "body": [
      "A Coprel alerta os cooperados sobre golpistas que utilizam o nome da cooperativa para aplicar fraudes por telefone, WhatsApp e redes sociais. Os criminosos se passam por funcionários da Coprel para obter dados pessoais e financeiros.",
      "A cooperativa reforça que nunca solicita senhas, dados bancários ou pagamentos por meios não oficiais. Em caso de dúvida, o cooperado deve entrar em contato diretamente com a Coprel pelos canais oficiais.",
      "Desconfie de ligações, mensagens ou e-mails que solicitem informações pessoais, dados de cartão ou pagamento de boletos fora dos canais habituais. Na dúvida, desligue e ligue para o 0800 da Coprel."
    ],
    "quote": None,
    "section_color": "alert",
    "related": [],
  },
  {
    "id": "coprel-cast",
    "section": "comunidade",
    "title": "Coprel Cast: o podcast da cooperativa",
    "byline": "Comunicação",
    "lead": "O Coprel Cast leva informação e entretenimento aos cooperados, abordando temas como energia, telecom, cooperativismo e desenvolvimento regional.",
    "body": [
      "O Coprel Cast é o podcast oficial da cooperativa, disponível nas principais plataformas de áudio. Com episódios quinzenais, o programa aborda temas relevantes para os cooperados.",
      "Entre os assuntos abordados estão novidades sobre energia e telecomunicações, dicas de segurança, histórias de cooperados, entrevistas com gestores e informações sobre os serviços da cooperativa.",
      "O podcast é mais um canal de comunicação que aproxima a Coprel dos seus associados, levando conteúdo de qualidade de forma acessível e moderna."
    ],
    "quote": None,
    "section_color": None,
    "related": [],
  },
  {
    "id": "yotta-telecom",
    "section": "telecom",
    "featured": True,
    "title": "Coprel Telecom integra a YOTTA e fortalece rede nacional",
    "subtitle": "Parceria estratégica amplia capacidade de backbone e garante redundância para os assinantes da cooperativa",
    "byline": "Infraestrutura Telecom",
    "lead": "A Coprel Telecom passa a integrar a rede YOTTA, fortalecendo sua infraestrutura de backbone e garantindo maior redundância e capacidade de tráfego para os assinantes.",
    "body": [
      "A Coprel Telecom passa a integrar a rede YOTTA, fortalecendo sua infraestrutura de backbone e garantindo maior redundância e capacidade de tráfego de dados para os assinantes em toda a área de atuação.",
      "A YOTTA é uma rede de transporte de dados de alta capacidade que interliga provedores regionais em todo o Brasil, proporcionando rotas alternativas e maior resiliência no tráfego de internet.",
      "A integração permite à Coprel Telecom oferecer velocidades ainda maiores e uma experiência mais estável para os assinantes, especialmente em horários de pico de consumo.",
      "Com a parceria, a cooperativa reforça seu compromisso de levar a melhor conectividade para o interior do Rio Grande do Sul, competindo em igualdade de condições com as grandes operadoras nacionais."
    ],
    "quote": None,
    "section_color": "telecom",
    "related": ["novas-lojas", "escolas-conectadas"],
  },
  {
    "id": "novas-lojas",
    "section": "telecom",
    "title": "Novas lojas em Tupanciretã e Júlio de Castilhos",
    "byline": "Expansão Comercial",
    "lead": "A Coprel Telecom inaugura novas lojas em Tupanciretã e Júlio de Castilhos, ampliando o atendimento presencial aos assinantes.",
    "body": [
      "A Coprel Telecom inaugura novas lojas em Tupanciretã e Júlio de Castilhos, ampliando o atendimento presencial e a proximidade com os assinantes nessas regiões.",
      "As novas unidades oferecem atendimento completo para contratação de planos, suporte técnico, pagamento de faturas e informações sobre os serviços de internet por fibra óptica, telefonia e Watch TV.",
      "A expansão da rede de lojas faz parte da estratégia da Coprel Telecom de estar cada vez mais presente nas comunidades atendidas, com atendimento humanizado e próximo do cliente."
    ],
    "quote": None,
    "section_color": "telecom",
    "related": ["yotta-telecom"],
  },
  {
    "id": "energia-campo",
    "section": "comunidade",
    "featured": True,
    "title": "Energia e conexão impulsionam histórias no campo",
    "subtitle": "Cooperados compartilham como os serviços da Coprel transformam a vida e os negócios no meio rural",
    "byline": "Histórias Coprelianas",
    "lead": "Energia elétrica de qualidade e internet por fibra óptica chegam ao campo gaúcho, transformando a realidade dos produtores rurais e suas famílias.",
    "body": [
      "Energia elétrica de qualidade e internet por fibra óptica chegam ao campo gaúcho pela Coprel, transformando a realidade dos produtores rurais e suas famílias. As histórias de cooperados mostram como infraestrutura faz a diferença no dia a dia.",
      "No interior de Ibirubá, a família de um cooperado conta como a chegada da fibra óptica permitiu monitorar remotamente o sistema de irrigação da lavoura, gerando economia de água e energia.",
      "Em Tapejara, uma produtora rural relata que o acesso à internet de alta velocidade possibilitou a comercialização online de seus produtos, abrindo novos mercados sem sair da propriedade.",
      "\"A Coprel nos dá a energia para produzir e a internet para vender. É a cooperativa trabalhando pelo cooperado\", resume um associado da região de Cruz Alta.",
      "As histórias refletem o impacto social e econômico da atuação da Coprel, que vai além do fornecimento de serviços: é a promoção do desenvolvimento regional através da infraestrutura cooperativa."
    ],
    "quote": {"text": "A Coprel nos dá a energia para produzir e a internet para vender. É a cooperativa trabalhando pelo cooperado.", "author": "Cooperado", "role": "Região de Cruz Alta"},
    "section_color": "comunidade",
    "related": ["coprel-ecologia", "coprel-cast"],
  },
  {
    "id": "escolas-conectadas",
    "section": "telecom",
    "title": "Conectando escolas, transformando futuros",
    "byline": "Inclusão Digital",
    "lead": "O projeto de conectividade escolar da Coprel Telecom leva internet de alta velocidade a escolas rurais do RS.",
    "body": [
      "A Coprel Telecom avança no projeto de conectividade escolar que leva internet por fibra óptica de alta velocidade a escolas rurais do Rio Grande do Sul. A iniciativa conta com recursos do FUST aprovados pelo BNDES.",
      "As escolas beneficiadas passam a contar com internet de alta velocidade, permitindo o uso de plataformas educacionais digitais, videoconferências e conteúdos multimídia em sala de aula.",
      "\"Conectar escolas rurais é abrir portas para o futuro dessas crianças. A educação digital não pode ser privilégio só das cidades\", destaca o gerente da Coprel Telecom.",
      "O projeto já beneficia milhares de alunos em dezenas de escolas na área de atuação da cooperativa."
    ],
    "quote": {"text": "Conectar escolas rurais é abrir portas para o futuro dessas crianças.", "author": "Gerência Coprel Telecom", "role": ""},
    "section_color": "telecom",
    "related": ["yotta-telecom"],
  },
  {
    "id": "coprel-ecologia",
    "section": "comunidade",
    "title": "Coprel Ecologia: 21 anos de educação ambiental",
    "byline": "Sustentabilidade",
    "lead": "O programa Coprel Ecologia completa 21 edições, consolidando-se como referência em educação ambiental na região.",
    "body": [
      "O programa Coprel Ecologia completa 21 edições, consolidando-se como uma das principais iniciativas de educação ambiental na região norte do Rio Grande do Sul.",
      "Ao longo de mais de duas décadas, o programa já envolveu milhares de estudantes e professores em atividades de conscientização sobre preservação ambiental, uso racional de energia e sustentabilidade.",
      "A cada edição, escolas da área de atuação da Coprel participam de projetos práticos de educação ambiental, com premiação para os melhores trabalhos.",
      "O Coprel Ecologia reforça o compromisso da cooperativa com o desenvolvimento sustentável das comunidades, unindo educação e responsabilidade ambiental."
    ],
    "quote": None,
    "section_color": None,
    "related": ["energia-campo"],
  },
  {
    "id": "auxilio-peculio",
    "section": "cooperativismo",
    "title": "Auxílio Pecúlio: valores ampliados para os cooperados",
    "byline": "Benefícios",
    "lead": "A Coprel amplia os valores do Auxílio Pecúlio, benefício exclusivo dos cooperados que garante assistência financeira em momentos difíceis.",
    "body": [
      "A Coprel amplia os valores do Auxílio Pecúlio, benefício exclusivo dos cooperados que garante assistência financeira em casos de falecimento ou invalidez. Os novos valores foram aprovados em assembleia.",
      "O Auxílio Pecúlio é uma das vantagens de ser cooperado da Coprel, oferecendo segurança e amparo financeiro para as famílias associadas em momentos de necessidade.",
      "Para ter direito ao benefício, o cooperado deve estar em dia com suas obrigações junto à cooperativa. Os detalhes sobre valores e condições podem ser consultados nas agências da Coprel."
    ],
    "quote": None,
    "section_color": None,
    "related": ["assembleia"],
  },
  {
    "id": "assembleia",
    "section": "cooperativismo",
    "featured": True,
    "title": "Assembleia Geral Ordinária reúne cooperados",
    "subtitle": "Momento democrático reúne associados para deliberar sobre os rumos da cooperativa",
    "byline": "Governança Cooperativa",
    "lead": "A Assembleia Geral Ordinária da Coprel reúne cooperados de toda a área de atuação para apresentação de resultados e deliberações sobre o futuro da cooperativa.",
    "body": [
      "A Assembleia Geral Ordinária da Coprel reúne cooperados de toda a área de atuação para apresentação dos resultados do exercício, prestação de contas da diretoria e deliberações sobre os rumos da cooperativa.",
      "O momento é a expressão máxima da democracia cooperativista: cada cooperado tem direito a um voto, independentemente do volume de consumo ou do tamanho de sua propriedade.",
      "Durante a assembleia, são apresentados os investimentos realizados, os resultados financeiros e os planos para o próximo período. Os cooperados também votam sobre a destinação das sobras líquidas.",
      "\"A assembleia é o momento em que cada cooperado exerce seu papel de dono do negócio. É a governança democrática em ação\", destaca o presidente Jânio Vital Stefanello.",
      "A participação dos cooperados nas assembleias é incentivada pela Coprel como um exercício fundamental de cidadania cooperativista."
    ],
    "quote": {"text": "A assembleia é o momento em que cada cooperado exerce seu papel de dono do negócio.", "author": "Jânio Vital Stefanello", "role": "Presidente da Coprel"},
    "section_color": None,
    "related": ["auxilio-peculio", "conselho-consultivo"],
  },
  {
    "id": "conselho-consultivo",
    "section": "cooperativismo",
    "title": "Conselho Consultivo fortalece a governança participativa",
    "byline": "Governança",
    "lead": "Mais de 150 casais de conselheiros consultivos se reúnem para fortalecer a ligação entre cooperativa e comunidades.",
    "body": [
      "Mais de 150 casais de conselheiros consultivos, eleitos em seus municípios, se reúnem anualmente na sede social da Coprel em Ibirubá para fortalecer a governança participativa.",
      "Os conselheiros consultivos atuam como ponte entre a cooperativa e as comunidades locais, levando demandas e sugestões que ajudam a direcionar os investimentos e prioridades da Coprel.",
      "O encontro é uma oportunidade para apresentar os resultados da cooperativa, ouvir as necessidades das comunidades e alinhar as estratégias de atuação."
    ],
    "quote": None,
    "section_color": None,
    "related": ["assembleia"],
  },
  {
    "id": "subestacao-cruz-alta",
    "section": "energia",
    "title": "Nova subestação em Cruz Alta recebe investimento de R$ 40 milhões",
    "byline": "Infraestrutura",
    "lead": "A Coprel investe R$ 40 milhões na construção de uma nova subestação em Cruz Alta para atender a crescente demanda da região.",
    "body": [
      "A Coprel investe R$ 40 milhões na construção de uma nova subestação em Cruz Alta, município estratégico para o atendimento da crescente demanda energética da região.",
      "A nova subestação terá capacidade para atender o crescimento projetado para os próximos 15 anos, garantindo a qualidade e a confiabilidade do fornecimento de energia na região.",
      "O investimento reflete a importância de Cruz Alta como polo regional de serviços e agronegócio, com demanda crescente por energia elétrica de qualidade.",
      "A obra segue o planejamento de expansão do sistema elétrico da Coprel, aprovado pelos cooperados em assembleia."
    ],
    "quote": None,
    "section_color": None,
    "related": ["investimentos-100mi", "pch-jacui"],
  },
  {
    "id": "lavandas-turismo",
    "section": "comunidade",
    "title": "Lavandas, turismo e propósito: Caminhos de Lavanda",
    "byline": "Desenvolvimento Regional",
    "lead": "O projeto Caminhos de Lavanda transforma a paisagem e a economia de municípios da região, unindo turismo, agricultura e cooperativismo.",
    "body": [
      "O projeto Caminhos de Lavanda transforma a paisagem e a economia de municípios da região norte do Rio Grande do Sul, unindo turismo rural, agricultura familiar e valores cooperativistas.",
      "As plantações de lavanda atraem visitantes de todo o estado, gerando renda para as famílias rurais e movimentando o comércio local. A energia elétrica de qualidade e a internet por fibra óptica da Coprel são fundamentais para o funcionamento dos empreendimentos turísticos.",
      "O projeto é um exemplo de como a infraestrutura cooperativa impulsiona novas vocações econômicas nas comunidades atendidas pela Coprel.",
      "\"As lavandas são bonitas, mas o que faz o projeto funcionar é a infraestrutura. Sem energia confiável e internet boa, não conseguiríamos atender os turistas\", conta uma empreendedora rural."
    ],
    "quote": {"text": "As lavandas são bonitas, mas o que faz o projeto funcionar é a infraestrutura.", "author": "Empreendedora rural", "role": "Projeto Caminhos de Lavanda"},
    "section_color": "comunidade",
    "related": ["energia-campo", "coprel-ecologia"],
  },
  {
    "id": "maio-amarelo",
    "section": "comunidade",
    "title": "Maio Amarelo: Coprel na campanha pela segurança no trânsito",
    "byline": "Responsabilidade Social",
    "lead": "A Coprel participa do Maio Amarelo, campanha de conscientização sobre segurança no trânsito, com ações educativas para colaboradores e comunidade.",
    "body": [
      "A Coprel participa do Maio Amarelo, campanha mundial de conscientização sobre segurança no trânsito. A cooperativa promove ações educativas para colaboradores e comunidade.",
      "As atividades incluem palestras, distribuição de materiais informativos e ações nas redes sociais, reforçando a importância da atenção e do respeito às leis de trânsito.",
      "A segurança no trânsito é uma preocupação especial da Coprel, cujas equipes de campo percorrem diariamente estradas rurais e urbanas para manutenção da rede elétrica e de telecomunicações."
    ],
    "quote": None,
    "section_color": None,
    "related": [],
  },
]

# Palavra da Presidência
PALAVRA_PRESIDENCIA = {
    "title": "Palavra da Presidência",
    "author": "Jânio Vital Stefanello",
    "role": "Presidente da Coprel",
    "body": [
        "Prezados cooperados e cooperadas,",
        "É com grande satisfação que apresentamos mais uma edição do Informativo Coprel, nosso canal de comunicação direta com os associados e a comunidade.",
        "Nesta edição, destacamos os investimentos de R$ 100 milhões no sistema elétrico em 2025, que reforçam nosso compromisso com a qualidade e a expansão da rede de distribuição. Cada investimento é planejado para atender às necessidades reais dos nossos cooperados.",
        "Na frente de telecomunicações, a Coprel Telecom segue expandindo a rede de fibra óptica, levando internet de alta velocidade para o campo e para as cidades. A integração com a rede YOTTA e a abertura de novas lojas demonstram nosso empenho em oferecer os melhores serviços.",
        "O cooperativismo é a nossa essência. Seguimos trabalhando com transparência, governança participativa e foco no desenvolvimento das comunidades que atendemos.",
        "Boa leitura!",
    ],
}

# Article lookup tables
ART_BY_ID = {a["id"]: a for a in ARTICLES}
ART_BY_SECTION = {}
for a in ARTICLES:
    ART_BY_SECTION.setdefault(a["section"], []).append(a)

# Article visual treatments
ARTICLE_VISUALS = {
    "investimentos-100mi": {"icon":"💡","grad":"linear-gradient(135deg,#1B1464 0%,#2d2399 60%,#C5E505 100%)","accent":"#C5E505"},
    "pch-jacui":           {"icon":"💧","grad":"linear-gradient(135deg,#0c4a6e 0%,#0284c7 50%,#67e8f9 100%)","accent":"#67e8f9"},
    "sandbox-tarifario":   {"icon":"📋","grad":"linear-gradient(135deg,#1B1464 0%,#312e81 50%,#a78bfa 100%)","accent":"#a78bfa"},
    "reajuste-aneel":      {"icon":"📊","grad":"linear-gradient(135deg,#1e3a5f 0%,#1B1464 50%,#C5E505 100%)","accent":"#C5E505"},
    "credito-direto":      {"icon":"💳","grad":"linear-gradient(135deg,#064e3b 0%,#047857 50%,#34d399 100%)","accent":"#34d399"},
    "golpistas-alerta":    {"icon":"🔒","grad":"linear-gradient(135deg,#0f172a 0%,#1B1464 60%,#ef4444 100%)","accent":"#ef4444"},
    "coprel-cast":         {"icon":"🎙","grad":"linear-gradient(135deg,#1B1464 0%,#7c3aed 50%,#C5E505 100%)","accent":"#C5E505"},
    "yotta-telecom":       {"icon":"🌐","grad":"linear-gradient(135deg,#0d0b3e 0%,#1B1464 50%,#06b6d4 100%)","accent":"#06b6d4"},
    "novas-lojas":         {"icon":"🏪","grad":"linear-gradient(135deg,#854d0e 0%,#d97706 50%,#fbbf24 100%)","accent":"#fbbf24"},
    "energia-campo":       {"icon":"🌾","grad":"linear-gradient(135deg,#064e3b 0%,#059669 50%,#a3e635 100%)","accent":"#a3e635"},
    "escolas-conectadas":  {"icon":"🎓","grad":"linear-gradient(135deg,#1e3a5f 0%,#0ea5e9 50%,#7dd3fc 100%)","accent":"#7dd3fc"},
    "coprel-ecologia":     {"icon":"🌿","grad":"linear-gradient(135deg,#064e3b 0%,#059669 50%,#bbf7d0 100%)","accent":"#bbf7d0"},
    "auxilio-peculio":     {"icon":"🤝","grad":"linear-gradient(135deg,#1B1464 0%,#312e81 50%,#C5E505 100%)","accent":"#C5E505"},
    "assembleia":          {"icon":"🏛","grad":"linear-gradient(135deg,#1B1464 0%,#1e3a5f 50%,#94a3b8 100%)","accent":"#94a3b8"},
    "conselho-consultivo": {"icon":"👥","grad":"linear-gradient(135deg,#1B1464 0%,#4338ca 50%,#818cf8 100%)","accent":"#818cf8"},
    "subestacao-cruz-alta":{"icon":"⚡","grad":"linear-gradient(135deg,#0d0b3e 0%,#1B1464 60%,#f59e0b 100%)","accent":"#f59e0b"},
    "lavandas-turismo":    {"icon":"💜","grad":"linear-gradient(135deg,#581c87 0%,#9333ea 50%,#d8b4fe 100%)","accent":"#d8b4fe"},
    "maio-amarelo":        {"icon":"🚗","grad":"linear-gradient(135deg,#854d0e 0%,#d97706 50%,#fde047 100%)","accent":"#fde047"},
}

SVG_ILLUST = {}

# ── CSS ───────────────────────────────────────────────────────
CSS = """
*{margin:0;padding:0;box-sizing:border-box}
:root{
  --navy:#1B1464;--lime:#C5E505;
  --paper:#ffffff;--bg:#f4f4f4;--ink:#222;--rule:#ddd;
  --serif:'Playfair Display',Georgia,serif;
  --body-serif:'Libre Baskerville',Georgia,serif;
  --sans:'Montserrat',Arial,sans-serif;
  --shadow:0 1px 3px rgba(0,0,0,.08);
  --radius:6px;
}

body{font-family:var(--body-serif);background:var(--bg);color:var(--ink);-webkit-font-smoothing:antialiased}

/* ── MASTHEAD ── replicates the printed lime banner */
.masthead-banner{
  background:var(--lime);padding:.8rem 2rem;display:flex;align-items:center;
  justify-content:space-between;flex-wrap:wrap;gap:.5rem;
}
.masthead-brand{display:flex;align-items:baseline;gap:.5rem}
.masthead-brand .info{font-family:var(--serif);font-size:1.1rem;font-style:italic;color:var(--navy);font-weight:400}
.masthead-brand .coprel{font-family:var(--serif);font-size:3.2rem;font-weight:900;color:var(--navy);line-height:1;letter-spacing:.02em}
.masthead-edition{font-family:var(--sans);font-size:.7rem;color:var(--navy);text-align:right;line-height:1.6}
.masthead-edition strong{font-size:.85rem}

/* Logo bar */
.logo-bar{background:var(--navy);padding:.6rem 2rem;display:flex;align-items:center;justify-content:space-between;gap:1rem}
.logo-bar img{height:40px;width:auto}
.logo-bar-text{font-family:var(--sans);font-size:.65rem;color:rgba(255,255,255,.7);text-align:right;line-height:1.5}

/* Newspaper body */
.newspaper{max-width:100%;margin:0 auto;background:var(--paper)}

/* ── NAVIGATION ── */
.nav-bar{display:flex;overflow-x:auto;-webkit-overflow-scrolling:touch;background:var(--navy);position:sticky;top:0;z-index:50;scrollbar-width:none}
.nav-bar::-webkit-scrollbar{display:none}
.nav-bar button{flex:0 0 auto;padding:.7rem 1.4rem;font-family:var(--sans);font-size:.65rem;font-weight:600;text-transform:uppercase;letter-spacing:.12em;border:none;background:transparent;color:rgba(255,255,255,.6);cursor:pointer;transition:all .2s;border-bottom:3px solid transparent;white-space:nowrap}
.nav-bar button:hover{color:#fff;background:rgba(255,255,255,.06)}
.nav-bar button.active{color:#fff;border-bottom-color:var(--lime);background:rgba(197,229,5,.1)}

/* ── PAGES ── */
.page{display:none;animation:fadeIn .3s ease}
.page.active{display:block}
@keyframes fadeIn{from{opacity:0}to{opacity:1}}

/* ── COVER PAGE ── */
.cover-hero{
  position:relative;width:100%;min-height:420px;
  display:flex;align-items:flex-end;padding:2rem;
  overflow:hidden;
}
.cover-hero .hero-bg{
  position:absolute;top:0;left:0;width:100%;height:100%;z-index:0;
  display:flex;align-items:center;justify-content:center;
  font-size:5rem;
}
.cover-hero .hero-bg .img-pattern{position:absolute;top:0;left:0;width:100%;height:100%;z-index:1}
.cover-hero .hero-overlay{
  position:absolute;bottom:0;left:0;width:100%;
  background:linear-gradient(to top,rgba(0,0,0,.75) 0%,rgba(0,0,0,.3) 50%,transparent 100%);
  padding:2.5rem 2rem 2rem;z-index:2;
}
.cover-hero .hero-title{font-family:var(--serif);font-size:2.4rem;font-weight:900;color:#fff;line-height:1.12;margin-bottom:.5rem;text-shadow:0 2px 8px rgba(0,0,0,.3)}
.cover-hero .hero-sub{font-family:var(--sans);font-size:.85rem;color:rgba(255,255,255,.9);line-height:1.5}
.cover-hero .hero-cta{
  display:inline-block;margin-top:.8rem;font-family:var(--sans);font-size:.7rem;font-weight:700;
  color:var(--navy);background:var(--lime);padding:.5rem 1.2rem;border-radius:4px;
  cursor:pointer;text-transform:uppercase;letter-spacing:.08em;transition:all .2s;border:none;
}
.cover-hero .hero-cta:hover{background:#d4f00a;transform:translateY(-1px)}

/* Cover preview cards */
.cover-previews{display:grid;grid-template-columns:repeat(3,1fr);gap:0;border-top:4px solid var(--lime)}
.cover-preview-card{
  display:flex;align-items:center;gap:1rem;padding:1.2rem 1.5rem;
  border-right:1px solid var(--rule);cursor:pointer;transition:background .2s;
  background:var(--paper);
}
.cover-preview-card:last-child{border-right:none}
.cover-preview-card:hover{background:rgba(197,229,5,.06)}
.cover-preview-thumb{
  width:60px;height:60px;border-radius:50%;flex-shrink:0;
  display:flex;align-items:center;justify-content:center;font-size:1.6rem;
  overflow:hidden;
}
.cover-preview-text h4{font-family:var(--serif);font-size:.82rem;font-weight:700;color:var(--ink);line-height:1.25;margin-bottom:.2rem}
.cover-preview-text p{font-family:var(--sans);font-size:.68rem;color:#888;line-height:1.4}

/* ── PALAVRA DA PRESIDENCIA ── */
.palavra-section{padding:2rem;max-width:1100px;margin:0 auto}
.palavra-header{
  display:flex;align-items:center;gap:.8rem;margin-bottom:1.5rem;
  padding-bottom:1rem;border-bottom:3px solid var(--navy);
}
.palavra-header h3{font-family:var(--serif);font-size:1.6rem;font-weight:900;color:var(--navy)}
.palavra-photo{
  width:100px;height:100px;border-radius:50%;flex-shrink:0;
  background:linear-gradient(135deg,var(--navy),#2d2399);
  display:flex;align-items:center;justify-content:center;font-size:2.5rem;
  border:3px solid var(--lime);
}
.palavra-body{columns:2;column-gap:2rem;column-rule:1px solid var(--rule);font-size:.9rem;line-height:1.75;text-align:justify;hyphens:auto}
.palavra-body p{margin-bottom:.8rem;break-inside:avoid}
.palavra-sig{margin-top:1.2rem;font-family:var(--serif);font-style:italic;color:var(--navy);font-size:.85rem}
.palavra-sig strong{font-style:normal;font-weight:700;display:block;font-size:.95rem}
.palavra-sig span{font-family:var(--sans);font-size:.7rem;color:#888;font-style:normal}

/* ── ARTICLE PAGES ── magazine layout */
.section-page{padding:2rem;max-width:1100px;margin:0 auto}

/* Section header with colored accent */
.section-header{
  display:flex;align-items:center;gap:1rem;margin-bottom:1.5rem;
  padding-bottom:.8rem;border-bottom:3px solid var(--navy);
}
.section-header h2{font-family:var(--serif);font-size:2rem;font-weight:900;color:var(--navy);line-height:1.1}
.section-header .section-label{
  font-family:var(--sans);font-size:.6rem;font-weight:700;text-transform:uppercase;
  letter-spacing:.15em;color:#fff;background:var(--navy);padding:.3rem .8rem;border-radius:3px;
}
/* Section-specific label colors */
.section-label-telecom{background:#d97706 !important}
.section-label-comunidade{background:#be185d !important}
.section-label-alert{background:#dc2626 !important}

/* Featured article in section */
.featured-article{margin-bottom:2rem;padding-bottom:1.5rem;border-bottom:2px solid var(--rule)}
.featured-article .feat-img{width:100%;aspect-ratio:21/9;border-radius:var(--radius);overflow:hidden;margin-bottom:1.2rem}
.featured-article h3{font-family:var(--serif);font-size:1.8rem;font-weight:900;color:var(--navy);line-height:1.15;margin-bottom:.4rem;cursor:pointer}
.featured-article h3:hover{color:#2d2399}
.featured-article .feat-sub{font-family:var(--sans);font-size:.82rem;color:#666;line-height:1.5;margin-bottom:.5rem}
.featured-article .byline{font-family:var(--sans);font-size:.65rem;color:#999;margin-bottom:.6rem}
.featured-article .feat-lead{font-size:.92rem;line-height:1.7;color:#444;columns:2;column-gap:2rem;column-rule:1px solid var(--rule)}

/* Article grid */
.article-grid{display:grid;grid-template-columns:1fr 1fr;gap:1.5rem}

/* Preview card - magazine style */
.preview-card{cursor:pointer;transition:all .2s;padding-bottom:1.2rem;border-bottom:1px solid var(--rule)}
.preview-card:hover{transform:translateX(4px)}
.preview-card .card-img{width:100%;aspect-ratio:16/9;border-radius:var(--radius);overflow:hidden;margin-bottom:.8rem}
.preview-card h4{font-family:var(--serif);font-size:1.05rem;font-weight:700;color:var(--ink);line-height:1.25;margin-bottom:.3rem}
.preview-card .byline{font-family:var(--sans);font-size:.6rem;color:#999;margin-bottom:.4rem}
.preview-card .card-lead{font-size:.82rem;color:#666;line-height:1.5}
.preview-card .read-more{font-family:var(--sans);font-size:.62rem;font-weight:700;color:var(--navy);text-transform:uppercase;letter-spacing:.08em;margin-top:.4rem;display:inline-block}

/* ── QUOTE BLOCK ── lime "66" marks like the printed edition */
.quote-block{
  position:relative;padding:1.5rem 1.5rem 1.5rem 3rem;margin:1.5rem 0;
  background:rgba(197,229,5,.08);border-radius:var(--radius);
}
.quote-block::before{
  content:'"';position:absolute;top:.3rem;left:.6rem;
  font-family:var(--serif);font-size:4rem;font-weight:900;
  color:var(--lime);line-height:1;
}
.quote-block p{font-family:var(--serif);font-size:1rem;font-style:italic;color:var(--navy);line-height:1.5}
.quote-block cite{
  display:block;margin-top:.6rem;font-family:var(--sans);font-size:.72rem;
  font-style:normal;font-weight:600;
}
.quote-block cite .name{
  color:#fff;background:var(--lime);padding:.15rem .5rem;border-radius:3px;
  display:inline-block;
}
.quote-block cite .role{color:#888;margin-left:.3rem}

/* ── INFO BOX ── */
.info-box{background:rgba(27,20,100,.04);border-left:4px solid var(--lime);padding:1rem 1.2rem;margin:1rem 0;border-radius:0 var(--radius) var(--radius) 0}
.info-box h4{font-family:var(--sans);font-size:.7rem;font-weight:700;color:var(--navy);text-transform:uppercase;letter-spacing:.08em;margin-bottom:.4rem}
.info-box p{font-size:.82rem;line-height:1.55;color:#444}

/* ── ALERT BOX ── navy background for security alerts */
.alert-box{background:var(--navy);color:#fff;padding:1.5rem;border-radius:var(--radius);margin:1rem 0}
.alert-box h4{font-family:var(--sans);font-size:.7rem;font-weight:700;color:var(--lime);text-transform:uppercase;letter-spacing:.1em;margin-bottom:.5rem}
.alert-box p{font-size:.85rem;line-height:1.6;color:rgba(255,255,255,.9)}

/* ── FULL ARTICLE ── */
.article-full{display:none;padding:2rem;max-width:1100px;margin:0 auto;animation:fadeIn .3s ease}
.article-full.active{display:block}
.article-full .back-btn{
  font-family:var(--sans);font-size:.68rem;font-weight:700;color:var(--navy);
  text-transform:uppercase;letter-spacing:.08em;cursor:pointer;
  border:2px solid var(--navy);background:transparent;padding:.45rem 1rem;
  border-radius:4px;margin-bottom:1.5rem;display:inline-flex;align-items:center;gap:.4rem;transition:all .2s;
}
.article-full .back-btn:hover{background:var(--navy);color:#fff}
.article-full .back-btn::before{content:'\\2190'}
.article-full .art-section-label{
  font-family:var(--sans);font-size:.6rem;font-weight:700;text-transform:uppercase;
  letter-spacing:.15em;color:#fff;background:var(--navy);padding:.25rem .7rem;border-radius:3px;
  display:inline-block;margin-bottom:.8rem;
}
.article-full .article-hero{width:100%;aspect-ratio:21/9;border-radius:var(--radius);overflow:hidden;margin-bottom:1.5rem}
.article-full h2{font-family:var(--serif);font-size:2.2rem;font-weight:900;color:var(--navy);line-height:1.12;margin-bottom:.4rem}
.article-full .lead-subtitle{font-family:var(--sans);font-size:.85rem;color:#666;margin-bottom:.6rem;line-height:1.5}
.article-full .byline{font-family:var(--sans);font-size:.65rem;color:#999;margin-bottom:1.2rem;padding-bottom:.8rem;border-bottom:1px solid var(--rule)}
.article-full .full-body{font-size:.93rem;line-height:1.78;text-align:justify;hyphens:auto;columns:2;column-gap:2rem;column-rule:1px solid var(--rule)}
.article-full .full-body p{margin-bottom:1rem;break-inside:avoid}
.article-full .full-body p:first-child::first-letter{float:left;font-family:var(--serif);font-size:3.6rem;font-weight:900;color:var(--navy);line-height:.82;padding-right:.1em;margin-top:.05em}
.related-articles{margin-top:2rem;padding-top:1.5rem;border-top:3px solid var(--navy)}
.related-articles h4{font-family:var(--sans);font-size:.7rem;font-weight:700;color:var(--navy);text-transform:uppercase;letter-spacing:.1em;margin-bottom:.8rem}
.related-grid{display:grid;grid-template-columns:repeat(3,1fr);gap:1rem}
.related-card{cursor:pointer;padding:.8rem;border-radius:var(--radius);transition:all .2s;background:var(--bg)}
.related-card:hover{background:rgba(197,229,5,.1);transform:translateY(-2px)}
.related-card h5{font-family:var(--serif);font-size:.85rem;font-weight:700;color:var(--ink);line-height:1.25;margin-bottom:.2rem}
.related-card .byline{font-size:.58rem}

/* ── IMAGE PLACEHOLDER ── */
.img-placeholder{
  width:100%;height:100%;display:flex;flex-direction:column;align-items:center;justify-content:center;
  font-family:var(--sans);overflow:hidden;position:relative;
}
.img-pattern{
  position:absolute;top:0;left:0;width:100%;height:100%;
  background:radial-gradient(circle at 20% 80%,rgba(255,255,255,.1) 0%,transparent 50%),
    radial-gradient(circle at 80% 20%,rgba(255,255,255,.06) 0%,transparent 50%),
    radial-gradient(circle at 50% 50%,rgba(0,0,0,.08) 0%,transparent 70%);
  z-index:1;
}
.img-icon{font-size:3rem;z-index:2;position:relative;filter:drop-shadow(0 2px 6px rgba(0,0,0,.3));margin-bottom:.3rem}
.img-placeholder span{
  color:rgba(255,255,255,.9);font-size:.68rem;font-weight:600;letter-spacing:.05em;
  z-index:2;text-align:center;padding:.3rem .7rem;position:relative;
  background:rgba(0,0,0,.3);border-radius:16px;backdrop-filter:blur(4px);
}

/* ── CROSSWORD ── */
.cw-wrap{max-width:520px;margin:0 auto;padding:2rem}
.cw-intro{font-size:.85rem;color:#666;margin:.6rem 0 1rem;font-family:var(--sans)}
.cw-grid-scroll{width:100%;overflow-x:auto;-webkit-overflow-scrolling:touch;padding-bottom:.5rem}
#cw-grid{display:inline-grid;gap:1px;background:var(--navy);border:2px solid var(--navy);margin-bottom:1rem;border-radius:4px;overflow:hidden}
.cw-cell{width:28px;height:28px;position:relative;background:#fff;min-width:0}
.cw-cell.black{background:var(--navy)}
.cw-cell input{width:100%;height:100%;border:none;text-align:center;font-family:var(--sans);font-size:.75rem;font-weight:700;text-transform:uppercase;background:transparent;color:var(--ink);outline:none;padding:0;-webkit-appearance:none;border-radius:0}
.cw-cell input:focus{background:rgba(197,229,5,.3)}
.cw-cell .cw-num{position:absolute;top:1px;left:2px;font-size:.45rem;font-weight:700;color:var(--navy);pointer-events:none;z-index:1;line-height:1}
.cw-cell.highlight{background:rgba(197,229,5,.18)}
.cw-cell.active-cell{background:rgba(197,229,5,.45)}
.cw-cell.correct input{color:#16a34a}
.cw-cell.wrong input{color:#dc2626}
.cw-clues{columns:2;column-gap:1.5rem;font-size:.8rem;line-height:1.5}
.cw-clues h4{font-family:var(--sans);font-size:.7rem;font-weight:700;color:var(--navy);text-transform:uppercase;letter-spacing:.1em;margin:.8rem 0 .3rem;break-after:avoid}
.cw-clues li{margin-bottom:.25rem;cursor:pointer;padding:3px 6px;border-radius:4px;list-style-position:inside;transition:background .1s}
.cw-clues li:hover{background:rgba(27,20,100,.06)}
.cw-btns{display:flex;flex-wrap:wrap;gap:.5rem;margin-top:.8rem;margin-bottom:1.2rem}
.cw-btns button{font-family:var(--sans);font-size:.68rem;font-weight:700;padding:.45rem 1rem;border:2px solid var(--navy);background:transparent;color:var(--navy);border-radius:4px;cursor:pointer;transition:all .15s}
.cw-btns button:hover{background:var(--navy);color:#fff}

/* ── FOOTER ── */
.newspaper-footer{background:var(--navy);color:rgba(255,255,255,.7);padding:1.5rem 2rem;font-family:var(--sans);font-size:.7rem;text-align:center;line-height:1.7}
.newspaper-footer a{color:var(--lime);text-decoration:none}
.newspaper-footer .footer-url{font-size:1rem;font-weight:700;color:#fff;margin-bottom:.3rem;letter-spacing:.05em}

/* Page number */
.page-num{font-family:var(--sans);font-size:.6rem;color:#999;text-align:center;padding:.8rem 0;letter-spacing:.05em}

/* ── DARK TOGGLE ── */
.dark-toggle{position:fixed;bottom:1rem;right:1rem;width:40px;height:40px;border-radius:50%;border:none;background:var(--navy);color:var(--lime);font-size:1rem;cursor:pointer;z-index:99;display:flex;align-items:center;justify-content:center;box-shadow:0 2px 10px rgba(0,0,0,.2);transition:all .2s}
.dark-toggle:hover{transform:scale(1.1)}

/* ── DARK MODE ── */
body.dark{--paper:#1a1a1a;--bg:#111;--ink:#ddd;--rule:#333}
body.dark .newspaper{background:var(--paper)}
body.dark .masthead-banner{background:#3a3a0a}
body.dark .masthead-brand .info,body.dark .masthead-brand .coprel{color:#ddd}
body.dark .masthead-edition{color:#ccc}
body.dark .nav-bar{background:#0d0a2e}
body.dark .cover-hero .hero-overlay{background:linear-gradient(to top,rgba(0,0,0,.85) 0%,rgba(0,0,0,.4) 50%,transparent 100%)}
body.dark .cover-preview-card{background:var(--paper);border-color:#333}
body.dark .cover-preview-text h4{color:#ddd}
body.dark .cover-preview-text p{color:#888}
body.dark .section-header h2{color:#ddd}
body.dark .featured-article h3{color:#ddd}
body.dark .featured-article .feat-lead{color:#aaa}
body.dark .preview-card h4{color:#ddd}
body.dark .preview-card .card-lead{color:#aaa}
body.dark .preview-card .read-more{color:var(--lime)}
body.dark .preview-card{border-bottom-color:#333}
body.dark .palavra-header h3{color:#ddd}
body.dark .palavra-body{color:#bbb;column-rule-color:#333}
body.dark .palavra-sig{color:var(--lime)}
body.dark .quote-block{background:rgba(197,229,5,.05)}
body.dark .quote-block p{color:#ddd}
body.dark .info-box{background:rgba(255,255,255,.03)}
body.dark .info-box h4{color:var(--lime)}
body.dark .info-box p{color:#aaa}
body.dark .article-full h2{color:#ddd}
body.dark .article-full .full-body{color:#bbb;column-rule-color:#333}
body.dark .article-full .full-body p:first-child::first-letter{color:var(--lime)}
body.dark .article-full .back-btn{border-color:var(--lime);color:var(--lime)}
body.dark .article-full .back-btn:hover{background:var(--lime);color:var(--navy)}
body.dark .article-full .art-section-label{background:rgba(197,229,5,.2);color:var(--lime)}
body.dark .related-articles{border-top-color:#333}
body.dark .related-articles h4{color:var(--lime)}
body.dark .related-card{background:#222}
body.dark .related-card h5{color:#ddd}
body.dark .cw-cell input{color:#ddd}
body.dark .cw-cell .cw-num{color:var(--lime)}
body.dark .cw-btns button{border-color:var(--lime);color:var(--lime)}
body.dark .cw-btns button:hover{background:var(--lime);color:var(--navy)}
body.dark .dark-toggle{background:var(--lime);color:var(--navy)}
body.dark .page-num{color:#666}
body.dark .img-placeholder{opacity:.85}

/* ── RESPONSIVE ── */
@media(max-width:768px){
  .masthead-banner{padding:.6rem 1rem;flex-direction:column;text-align:center}
  .masthead-brand .coprel{font-size:2.2rem}
  .masthead-edition{text-align:center}
  .logo-bar{padding:.5rem 1rem}
  .cover-hero{min-height:300px;padding:1.2rem}
  .cover-hero .hero-title{font-size:1.6rem}
  .cover-hero .hero-sub{font-size:.75rem}
  .cover-previews{grid-template-columns:1fr}
  .cover-preview-card{border-right:none;border-bottom:1px solid var(--rule)}
  .cover-preview-card:last-child{border-bottom:none}
  .section-page,.palavra-section{padding:1.2rem}
  .palavra-body{columns:1}
  .featured-article .feat-lead{columns:1}
  .article-grid{grid-template-columns:1fr}
  .article-full .full-body{columns:1}
  .article-full{padding:1.2rem}
  .article-full h2{font-size:1.5rem}
  .related-grid{grid-template-columns:1fr}
  .cw-wrap{padding:1rem}
  .cw-cell{width:24px;height:24px}
  .cw-cell input{font-size:.65rem}
  .cw-cell .cw-num{font-size:.4rem}
  .cw-clues{columns:1}
  .section-header h2{font-size:1.5rem}
  .featured-article h3{font-size:1.3rem}
}
@media(max-width:480px){
  .masthead-brand .coprel{font-size:1.8rem}
  .cover-hero{min-height:250px}
  .cover-hero .hero-title{font-size:1.3rem}
  .cw-cell{width:20px;height:20px}
  .cw-cell input{font-size:.55rem}
  .cw-cell .cw-num{font-size:.35rem}
}
"""

# ── HTML GENERATORS ────────────────────────────────────────────

def img_placeholder(label, art_id=None, style_override=None):
    vis = ARTICLE_VISUALS.get(art_id, {"icon":"✦", "grad":"linear-gradient(135deg,#1B1464,#2d2399,#C5E505)", "accent":"#C5E505"})
    return f'''<div class="img-placeholder" style="background:{style_override or vis['grad']}">
      <div class="img-pattern"></div>
      <div class="img-icon">{vis['icon']}</div>
      <span>{label}</span>
    </div>'''

def build_quote(q):
    if not q:
        return ""
    role_html = f'<span class="role">{q["role"]}</span>' if q.get("role") else ""
    return f'''<div class="quote-block">
      <p>{q["text"]}</p>
      <cite><span class="name">{q["author"]}</span>{role_html}</cite>
    </div>'''

def build_cover():
    main = ART_BY_ID["investimentos-100mi"]
    vis = ARTICLE_VISUALS.get(main["id"], {})

    # 3 preview cards at bottom
    previews = [
        ART_BY_ID.get("pch-jacui"),
        ART_BY_ID.get("yotta-telecom"),
        ART_BY_ID.get("energia-campo"),
    ]
    preview_html = ""
    for p in previews:
        if not p:
            continue
        pvis = ARTICLE_VISUALS.get(p["id"], {"icon":"✦","grad":"linear-gradient(135deg,#1B1464,#C5E505)","accent":"#C5E505"})
        preview_html += f'''<div class="cover-preview-card" onclick="openArticle('{p['id']}')">
          <div class="cover-preview-thumb" style="background:{pvis['grad']}">{pvis['icon']}</div>
          <div class="cover-preview-text">
            <h4>{p['title']}</h4>
            <p>{p['byline']}</p>
          </div>
        </div>'''

    # Palavra da Presidência
    pw = PALAVRA_PRESIDENCIA
    pw_body = "".join(f"<p>{p}</p>" for p in pw["body"])

    return f'''<section class="page active" id="page-capa">
    <div class="cover-hero" style="background:{vis.get('grad','')}">
      <div class="hero-bg" style="background:{vis.get('grad','')}">
        <div class="img-pattern"></div>
        <span style="font-size:6rem;z-index:1;filter:drop-shadow(0 4px 12px rgba(0,0,0,.3))">{vis.get('icon','💡')}</span>
      </div>
      <div class="hero-overlay">
        <div class="hero-title">{main['title']}</div>
        <div class="hero-sub">{main.get('subtitle','')}</div>
        <button class="hero-cta" onclick="openArticle('{main['id']}')">Leia a materia completa</button>
      </div>
    </div>
    <div class="cover-previews">
      {preview_html}
    </div>
    <div class="page-num">Informativo Coprel | Edição {edition_num}</div>
    <div class="palavra-section">
      <div class="palavra-header">
        <div class="palavra-photo">👤</div>
        <h3>{pw['title']}</h3>
      </div>
      <div class="palavra-body">{pw_body}</div>
      <div class="palavra-sig">
        <strong>{pw['author']}</strong>
        <span>{pw['role']}</span>
      </div>
    </div>
  </section>'''

def build_section_content(section_id):
    arts = ART_BY_SECTION.get(section_id, [])
    featured = [a for a in arts if a.get("featured")]
    others = [a for a in arts if not a.get("featured")]
    section_name = dict(SECTIONS).get(section_id, section_id)

    # Section label color
    label_cls = ""
    if section_id == "telecom":
        label_cls = "section-label-telecom"
    elif section_id == "comunidade":
        label_cls = "section-label-comunidade"

    header = f'''<div class="section-header">
      <span class="section-label {label_cls}">{section_name}</span>
      <h2>{section_name}</h2>
    </div>'''

    # Featured article
    feat_html = ""
    if featured:
        f = featured[0]
        vis = ARTICLE_VISUALS.get(f["id"], {})
        sub = f'<div class="feat-sub">{f.get("subtitle","")}</div>' if f.get("subtitle") else ""
        quote_html = build_quote(f.get("quote"))
        feat_html = f'''<div class="featured-article">
          <div class="feat-img">{img_placeholder(f.get('title',''), f['id'])}</div>
          <h3 onclick="openArticle('{f['id']}')">{f['title']}</h3>
          {sub}
          <div class="byline">{f['byline']}</div>
          <div class="feat-lead"><p>{f['lead']}</p></div>
          {quote_html}
        </div>'''

    # Other articles grid
    cards_html = ""
    for a in others:
        # Alert style for security articles
        if a.get("section_color") == "alert":
            cards_html += f'''<div class="preview-card" onclick="openArticle('{a['id']}')">
              <div class="alert-box">
                <h4>Alerta</h4>
                <p style="font-weight:700;font-size:.95rem;margin-bottom:.4rem">{a['title']}</p>
                <p>{a['lead']}</p>
              </div>
            </div>'''
        else:
            cards_html += f'''<div class="preview-card" onclick="openArticle('{a['id']}')">
              <div class="card-img">{img_placeholder(a.get('title',''), a['id'])}</div>
              <h4>{a['title']}</h4>
              <div class="byline">{a['byline']}</div>
              <div class="card-lead">{a['lead']}</div>
              <span class="read-more">Leia mais &#8594;</span>
            </div>'''

    return f'''<section class="page" id="page-{section_id}">
    <div class="section-page">
      {header}
      {feat_html}
      <div class="article-grid">{cards_html}</div>
    </div>
    <div class="page-num">Informativo Coprel | {section_name} | p. {SECTIONS.index((section_id, section_name))+2}</div>
  </section>'''

def build_section_cruzadas():
    return '''<section class="page" id="page-cruzadas">
    <div class="section-page">
      <div class="section-header">
        <span class="section-label">Passatempo</span>
        <h2>Palavras Cruzadas</h2>
      </div>
    </div>
    <div class="cw-wrap">
      <p class="cw-intro">Teste seus conhecimentos sobre energia e telecomunicações!</p>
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
    <div class="page-num">Informativo Coprel | Passatempo</div>
  </section>'''

def build_full_article(art):
    vis = ARTICLE_VISUALS.get(art["id"], {})
    sub = f'<div class="lead-subtitle">{art.get("subtitle","")}</div>' if art.get("subtitle") else ""
    paras = "".join(f"<p>{p}</p>" for p in art["body"])
    section_name = dict(SECTIONS).get(art["section"], art["section"])
    quote_html = build_quote(art.get("quote"))

    # Section label color
    label_cls = ""
    if art["section"] == "telecom":
        label_cls = "section-label-telecom"
    elif art["section"] == "comunidade":
        label_cls = "section-label-comunidade"
    elif art.get("section_color") == "alert":
        label_cls = "section-label-alert"

    # Related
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
              <h4>Leia tambem</h4>
              <div class="related-grid">{''.join(cards)}</div>
            </div>'''

    return f'''<div class="article-full" id="article-{art['id']}">
      <button class="back-btn" onclick="closeArticle('{art['section']}')">Voltar para {section_name}</button>
      <span class="art-section-label {label_cls}">{section_name}</span>
      <h2>{art['title']}</h2>
      {sub}
      <div class="byline">{art['byline']} | Informativo Coprel, Edicao {edition_num}</div>
      <div class="article-hero">{img_placeholder(art.get('title',''), art['id'])}</div>
      <div class="full-body">{paras}</div>
      {quote_html}
      {related_html}
    </div>'''

# ── JS ─────────────────────────────────────────────────────────
JS = r"""
document.querySelectorAll('.nav-bar button').forEach(btn=>{
  btn.addEventListener('click',()=>{
    document.querySelectorAll('.article-full').forEach(a=>a.classList.remove('active'));
    document.querySelectorAll('.nav-bar button').forEach(b=>b.classList.remove('active'));
    document.querySelectorAll('.page').forEach(p=>p.classList.remove('active'));
    btn.classList.add('active');
    document.getElementById('page-'+btn.dataset.page).classList.add('active');
    window.scrollTo({top:0,behavior:'smooth'});
  });
});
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
  document.querySelectorAll('.nav-bar button').forEach(b=>{
    b.classList.toggle('active',b.dataset.page===section);
  });
}
function toggleDark(){
  document.body.classList.toggle('dark');
  var btn=document.querySelector('.dark-toggle');
  btn.innerHTML=document.body.classList.contains('dark')?'&#9728;&#65039;':'&#127769;';
  try{localStorage.setItem('jc-dark',document.body.classList.contains('dark')?'1':'0')}catch(e){}
}
try{if(localStorage.getItem('jc-dark')==='1'){document.body.classList.add('dark');document.querySelector('.dark-toggle').innerHTML='&#9728;&#65039;'}}catch(e){}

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
sections_html = build_cover()
for sid, _ in SECTIONS:
    if sid not in ("capa", "cruzadas"):
        sections_html += "\n" + build_section_content(sid)
sections_html += "\n" + build_section_cruzadas()

articles_html = "\n".join(build_full_article(a) for a in ARTICLES)

nav_btns = ""
for sid, name in SECTIONS:
    cls = ' class="active"' if sid == "capa" else ""
    nav_btns += f'<button{cls} data-page="{sid}">{name}</button>'

js_final = JS.replace("CW_DATA_PLACEHOLDER", cw_json)

html = f"""<!DOCTYPE html>
<html lang="pt-BR">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1.0">
<title>Informativo Coprel - Edicao {edition_num}</title>
<meta name="description" content="Informativo Coprel - Jornal digital da Coprel Cooperativa">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link href="https://fonts.googleapis.com/css2?family=Libre+Baskerville:ital,wght@0,400;0,700;1,400&family=Montserrat:wght@400;500;600;700&family=Playfair+Display:wght@400;700;800;900&display=swap" rel="stylesheet">
<style>{CSS}</style>
</head>
<body>
<div class="newspaper">
  <div class="masthead-banner">
    <div class="masthead-brand">
      <span class="info">Informativo</span>
      <span class="coprel">Coprel</span>
    </div>
    <div class="masthead-edition">
      <strong>Edicao No {edition_num}</strong><br>
      {edition_date}<br>
      Ibiruba, RS
    </div>
  </div>
  <div class="logo-bar">
    <img src="{logo_b64}" alt="Coprel">
    <div class="logo-bar-text">Cooperativa de Energia e Desenvolvimento<br>coprel.com.br</div>
  </div>
  <nav class="nav-bar" id="nav">{nav_btns}</nav>
  {sections_html}
  {articles_html}
</div>
<footer class="newspaper-footer">
  <div class="footer-url">coprel.com.br</div>
  Cooperativa de Energia e Desenvolvimento &bull; Desde 1968<br>
  Ibiruba, RS<br>
  <span style="font-size:.6rem;color:#999;margin-top:.3rem;display:block">&copy; 2026 Coprel Cooperativa. Todos os direitos reservados.</span>
</footer>
<button class="dark-toggle" onclick="toggleDark()" title="Alternar modo escuro">&#127769;</button>
<script>{js_final}</script>
</body>
</html>"""

out = HERE / "index.html"
out.write_text(html, encoding="utf-8")
print(f"Built: {out} ({len(html):,} bytes)")
