#!/usr/bin/env python3
"""Generate the SAMPLES JS array from build.py articles + visuals."""
import json, re, textwrap

ARTICLES = [
  {
    "id": "investimentos-100mi", "section": "capa", "featured": True,
    "title": "Investimentos de R$ 100 milhoes no sistema eletrico em 2025",
    "subtitle": "Coprel reforca compromisso com a qualidade e expansao da rede de distribuicao de energia eletrica",
    "byline": "Redacao Informativo Coprel",
    "lead": "A Coprel destina R$ 100 milhoes em investimentos no sistema eletrico em 2025, contemplando ampliacao, manutencao e modernizacao da infraestrutura de distribuicao de energia nos mais de 70 municipios da area de atuacao.",
    "body": [
      "A Coprel destina R$ 100 milhoes em investimentos no sistema eletrico em 2025, contemplando ampliacao, manutencao e modernizacao da infraestrutura de distribuicao de energia nos mais de 70 municipios da area de atuacao da cooperativa no Rio Grande do Sul.",
      "Os recursos sao direcionados para a construcao de novas linhas de distribuicao, instalacao de transformadores, modernizacao de subestacoes e reforco da rede eletrica rural e urbana. O objetivo e garantir a qualidade e a confiabilidade do fornecimento de energia para os mais de 60 mil cooperados.",
      "Entre os projetos prioritarios estao a ampliacao da capacidade de subestacoes em municipios com crescimento acelerado da demanda, especialmente nas regioes com expansao do agronegocio e da agroindustria.",
      "A cooperativa tambem investe na automacao da rede, com instalacao de equipamentos de telecomando e monitoramento remoto que permitem identificar e resolver interrupcoes com maior agilidade.",
      "Os investimentos sao aprovados pelos cooperados em assembleia geral, seguindo o modelo de governanca democratica que e marca registrada do cooperativismo."
    ],
    "quote": {"text": "Investir na infraestrutura e investir no desenvolvimento das nossas comunidades.", "author": "Janio Vital Stefanello", "role": "Presidente da Coprel"},
    "related": ["pch-jacui", "sandbox-tarifario"],
  },
  {
    "id": "pch-jacui", "section": "energia", "featured": True,
    "title": "PCH Santo Antonio do Jacui: nova turbina reforca geracao da Coprel",
    "subtitle": "Instalacao de turbina na 12a pequena central hidreletrica amplia a capacidade de geracao propria da cooperativa",
    "byline": "Coprel Geracao",
    "lead": "A Coprel avanca na instalacao da turbina da PCH Santo Antonio do Jacui, a 12a pequena central hidreletrica do parque gerador da cooperativa, ampliando a capacidade de geracao propria.",
    "body": [
      "A Coprel avanca na instalacao da turbina da PCH Santo Antonio do Jacui, a 12a pequena central hidreletrica do parque gerador da cooperativa. O empreendimento representa um passo estrategico na ampliacao da capacidade de geracao propria.",
      "A PCH esta localizada no Rio Jacui e contribuira para a diversificacao da matriz energetica da Coprel, que combina fontes hidricas com investimentos em energias renovaveis.",
      "O projeto segue rigorosos padroes ambientais, incluindo programas de compensacao ambiental e monitoramento da fauna e flora na regiao do empreendimento.",
      "Com a conclusao da PCH Santo Antonio do Jacui, a Coprel fortalece sua posicao como uma das maiores geradoras entre as cooperativas de eletrificacao do Brasil, com um parque de 12 PCHs em operacao."
    ],
    "quote": None,
    "related": ["investimentos-100mi", "sandbox-tarifario"],
  },
  {
    "id": "sandbox-tarifario", "section": "energia", "featured": False,
    "title": "Sandbox Tarifario: inovacao regulatoria no setor eletrico",
    "subtitle": "",
    "byline": "Regulacao",
    "lead": "A ANEEL aprova projeto-piloto de sandbox tarifario que permite novas abordagens na regulacao de tarifas de energia eletrica.",
    "body": [
      "A Agencia Nacional de Energia Eletrica (ANEEL) aprovou um projeto-piloto de sandbox tarifario que permite novas abordagens na regulacao de tarifas de energia eletrica. A iniciativa abre espaco para que distribuidoras testem modelos inovadores.",
      "O sandbox regulatorio e um ambiente controlado onde empresas podem testar inovacoes que nao se enquadram nas normas vigentes, sem comprometer a seguranca do sistema.",
      "Para cooperativas como a Coprel, o sandbox representa uma oportunidade de desenvolver solucoes tarifarias mais adequadas a realidade dos cooperados, especialmente no meio rural."
    ],
    "quote": None,
    "related": ["investimentos-100mi"],
  },
  {
    "id": "reajuste-aneel", "section": "energia", "featured": False,
    "title": "ANEEL aprova reajuste das tarifas de energia",
    "subtitle": "",
    "byline": "Tarifas",
    "lead": "A ANEEL homologa o reajuste tarifario anual da Coprel, com impacto moderado para os consumidores da cooperativa.",
    "body": [
      "A Agencia Nacional de Energia Eletrica (ANEEL) homologou o reajuste tarifario anual da Coprel. O processo de revisao tarifaria avalia os custos de distribuicao, encargos setoriais e a parcela de compra de energia.",
      "A Coprel trabalha continuamente para manter suas tarifas entre as mais competitivas do estado, investindo em eficiencia operacional e na reducao de perdas tecnicas e comerciais.",
      "Os cooperados podem acompanhar a composicao da tarifa e os investimentos da cooperativa atraves dos canais de comunicacao e das assembleias gerais."
    ],
    "quote": None,
    "related": ["sandbox-tarifario"],
  },
  {
    "id": "credito-direto", "section": "energia", "featured": False,
    "title": "Credito direto com juros acessiveis para cooperados",
    "subtitle": "",
    "byline": "Servicos",
    "lead": "A Coprel oferece credito direto com condicoes diferenciadas para que cooperados realizem melhorias em suas propriedades.",
    "body": [
      "A Coprel oferece linha de credito direto com juros acessiveis para que os cooperados realizem melhorias em suas propriedades, especialmente em infraestrutura eletrica e eficiencia energetica.",
      "O programa facilita a aquisicao de equipamentos, adequacao de instalacoes e investimentos em energia solar, com condicoes de pagamento que cabem no orcamento das familias rurais e urbanas.",
      "O credito cooperativo e uma das vantagens de ser associado a Coprel, com taxas de juros mais baixas que as praticadas pelo mercado financeiro tradicional."
    ],
    "quote": None,
    "related": ["investimentos-100mi"],
  },
  {
    "id": "golpistas-alerta", "section": "energia", "featured": False,
    "title": "Alerta: golpistas se passando pela Coprel",
    "subtitle": "",
    "byline": "Seguranca",
    "lead": "A Coprel alerta cooperados sobre golpistas que utilizam o nome da cooperativa para aplicar fraudes por telefone, WhatsApp e redes sociais.",
    "body": [
      "A Coprel alerta os cooperados sobre golpistas que utilizam o nome da cooperativa para aplicar fraudes por telefone, WhatsApp e redes sociais. Os criminosos se passam por funcionarios da Coprel para obter dados pessoais e financeiros.",
      "A cooperativa reforca que nunca solicita senhas, dados bancarios ou pagamentos por meios nao oficiais. Em caso de duvida, o cooperado deve entrar em contato diretamente com a Coprel pelos canais oficiais.",
      "Desconfie de ligacoes, mensagens ou e-mails que solicitem informacoes pessoais, dados de cartao ou pagamento de boletos fora dos canais habituais. Na duvida, desligue e ligue para o 0800 da Coprel."
    ],
    "quote": None,
    "related": [],
  },
  {
    "id": "coprel-cast", "section": "comunidade", "featured": False,
    "title": "Coprel Cast: o podcast da cooperativa",
    "subtitle": "",
    "byline": "Comunicacao",
    "lead": "O Coprel Cast leva informacao e entretenimento aos cooperados, abordando temas como energia, telecom, cooperativismo e desenvolvimento regional.",
    "body": [
      "O Coprel Cast e o podcast oficial da cooperativa, disponivel nas principais plataformas de audio. Com episodios quinzenais, o programa aborda temas relevantes para os cooperados.",
      "Entre os assuntos abordados estao novidades sobre energia e telecomunicacoes, dicas de seguranca, historias de cooperados, entrevistas com gestores e informacoes sobre os servicos da cooperativa.",
      "O podcast e mais um canal de comunicacao que aproxima a Coprel dos seus associados, levando conteudo de qualidade de forma acessivel e moderna."
    ],
    "quote": None,
    "related": [],
  },
  {
    "id": "yotta-telecom", "section": "telecom", "featured": True,
    "title": "Coprel Telecom integra a YOTTA e fortalece rede nacional",
    "subtitle": "Parceria estrategica amplia capacidade de backbone e garante redundancia para os assinantes da cooperativa",
    "byline": "Infraestrutura Telecom",
    "lead": "A Coprel Telecom passa a integrar a rede YOTTA, fortalecendo sua infraestrutura de backbone e garantindo maior redundancia e capacidade de trafego para os assinantes.",
    "body": [
      "A Coprel Telecom passa a integrar a rede YOTTA, fortalecendo sua infraestrutura de backbone e garantindo maior redundancia e capacidade de trafego de dados para os assinantes em toda a area de atuacao.",
      "A YOTTA e uma rede de transporte de dados de alta capacidade que interliga provedores regionais em todo o Brasil, proporcionando rotas alternativas e maior resiliencia no trafego de internet.",
      "A integracao permite a Coprel Telecom oferecer velocidades ainda maiores e uma experiencia mais estavel para os assinantes, especialmente em horarios de pico de consumo.",
      "Com a parceria, a cooperativa reforca seu compromisso de levar a melhor conectividade para o interior do Rio Grande do Sul, competindo em igualdade de condicoes com as grandes operadoras nacionais."
    ],
    "quote": None,
    "related": ["novas-lojas", "escolas-conectadas"],
  },
  {
    "id": "novas-lojas", "section": "telecom", "featured": False,
    "title": "Novas lojas em Tupancireta e Julio de Castilhos",
    "subtitle": "",
    "byline": "Expansao Comercial",
    "lead": "A Coprel Telecom inaugura novas lojas em Tupancireta e Julio de Castilhos, ampliando o atendimento presencial aos assinantes.",
    "body": [
      "A Coprel Telecom inaugura novas lojas em Tupancireta e Julio de Castilhos, ampliando o atendimento presencial e a proximidade com os assinantes nessas regioes.",
      "As novas unidades oferecem atendimento completo para contratacao de planos, suporte tecnico, pagamento de faturas e informacoes sobre os servicos de internet por fibra optica, telefonia e Watch TV.",
      "A expansao da rede de lojas faz parte da estrategia da Coprel Telecom de estar cada vez mais presente nas comunidades atendidas, com atendimento humanizado e proximo do cliente."
    ],
    "quote": None,
    "related": ["yotta-telecom"],
  },
  {
    "id": "energia-campo", "section": "comunidade", "featured": True,
    "title": "Energia e conexao impulsionam historias no campo",
    "subtitle": "Cooperados compartilham como os servicos da Coprel transformam a vida e os negocios no meio rural",
    "byline": "Historias Coprelianas",
    "lead": "Energia eletrica de qualidade e internet por fibra optica chegam ao campo gaucho, transformando a realidade dos produtores rurais e suas familias.",
    "body": [
      "Energia eletrica de qualidade e internet por fibra optica chegam ao campo gaucho pela Coprel, transformando a realidade dos produtores rurais e suas familias. As historias de cooperados mostram como infraestrutura faz a diferenca no dia a dia.",
      "No interior de Ibiruba, a familia de um cooperado conta como a chegada da fibra optica permitiu monitorar remotamente o sistema de irrigacao da lavoura, gerando economia de agua e energia.",
      "Em Tapejara, uma produtora rural relata que o acesso a internet de alta velocidade possibilitou a comercializacao online de seus produtos, abrindo novos mercados sem sair da propriedade.",
      "As historias refletem o impacto social e economico da atuacao da Coprel, que vai alem do fornecimento de servicos: e a promocao do desenvolvimento regional atraves da infraestrutura cooperativa."
    ],
    "quote": {"text": "A Coprel nos da a energia para produzir e a internet para vender. E a cooperativa trabalhando pelo cooperado.", "author": "Cooperado", "role": "Regiao de Cruz Alta"},
    "related": ["coprel-ecologia", "coprel-cast"],
  },
  {
    "id": "escolas-conectadas", "section": "telecom", "featured": False,
    "title": "Conectando escolas, transformando futuros",
    "subtitle": "",
    "byline": "Inclusao Digital",
    "lead": "O projeto de conectividade escolar da Coprel Telecom leva internet de alta velocidade a escolas rurais do RS.",
    "body": [
      "A Coprel Telecom avanca no projeto de conectividade escolar que leva internet por fibra optica de alta velocidade a escolas rurais do Rio Grande do Sul. A iniciativa conta com recursos do FUST aprovados pelo BNDES.",
      "As escolas beneficiadas passam a contar com internet de alta velocidade, permitindo o uso de plataformas educacionais digitais, videoconferencias e conteudos multimidia em sala de aula.",
      "O projeto ja beneficia milhares de alunos em dezenas de escolas na area de atuacao da cooperativa."
    ],
    "quote": {"text": "Conectar escolas rurais e abrir portas para o futuro dessas criancas.", "author": "Gerencia Coprel Telecom", "role": ""},
    "related": ["yotta-telecom"],
  },
  {
    "id": "coprel-ecologia", "section": "comunidade", "featured": False,
    "title": "Coprel Ecologia: 21 anos de educacao ambiental",
    "subtitle": "",
    "byline": "Sustentabilidade",
    "lead": "O programa Coprel Ecologia completa 21 edicoes, consolidando-se como referencia em educacao ambiental na regiao.",
    "body": [
      "O programa Coprel Ecologia completa 21 edicoes, consolidando-se como uma das principais iniciativas de educacao ambiental na regiao norte do Rio Grande do Sul.",
      "Ao longo de mais de duas decadas, o programa ja envolveu milhares de estudantes e professores em atividades de conscientizacao sobre preservacao ambiental, uso racional de energia e sustentabilidade.",
      "A cada edicao, escolas da area de atuacao da Coprel participam de projetos praticos de educacao ambiental, com premiacao para os melhores trabalhos.",
      "O Coprel Ecologia reforca o compromisso da cooperativa com o desenvolvimento sustentavel das comunidades, unindo educacao e responsabilidade ambiental."
    ],
    "quote": None,
    "related": ["energia-campo"],
  },
  {
    "id": "auxilio-peculio", "section": "cooperativismo", "featured": False,
    "title": "Auxilio Peculio: valores ampliados para os cooperados",
    "subtitle": "",
    "byline": "Beneficios",
    "lead": "A Coprel amplia os valores do Auxilio Peculio, beneficio exclusivo dos cooperados que garante assistencia financeira em momentos dificeis.",
    "body": [
      "A Coprel amplia os valores do Auxilio Peculio, beneficio exclusivo dos cooperados que garante assistencia financeira em casos de falecimento ou invalidez. Os novos valores foram aprovados em assembleia.",
      "O Auxilio Peculio e uma das vantagens de ser cooperado da Coprel, oferecendo seguranca e amparo financeiro para as familias associadas em momentos de necessidade.",
      "Para ter direito ao beneficio, o cooperado deve estar em dia com suas obrigacoes junto a cooperativa. Os detalhes sobre valores e condicoes podem ser consultados nas agencias da Coprel."
    ],
    "quote": None,
    "related": ["assembleia"],
  },
  {
    "id": "assembleia", "section": "cooperativismo", "featured": True,
    "title": "Assembleia Geral Ordinaria reune cooperados",
    "subtitle": "Momento democratico reune associados para deliberar sobre os rumos da cooperativa",
    "byline": "Governanca Cooperativa",
    "lead": "A Assembleia Geral Ordinaria da Coprel reune cooperados de toda a area de atuacao para apresentacao de resultados e deliberacoes sobre o futuro da cooperativa.",
    "body": [
      "A Assembleia Geral Ordinaria da Coprel reune cooperados de toda a area de atuacao para apresentacao dos resultados do exercicio, prestacao de contas da diretoria e deliberacoes sobre os rumos da cooperativa.",
      "O momento e a expressao maxima da democracia cooperativista: cada cooperado tem direito a um voto, independentemente do volume de consumo ou do tamanho de sua propriedade.",
      "Durante a assembleia, sao apresentados os investimentos realizados, os resultados financeiros e os planos para o proximo periodo. Os cooperados tambem votam sobre a destinacao das sobras liquidas.",
      "A participacao dos cooperados nas assembleias e incentivada pela Coprel como um exercicio fundamental de cidadania cooperativista."
    ],
    "quote": {"text": "A assembleia e o momento em que cada cooperado exerce seu papel de dono do negocio.", "author": "Janio Vital Stefanello", "role": "Presidente da Coprel"},
    "related": ["auxilio-peculio", "conselho-consultivo"],
  },
  {
    "id": "conselho-consultivo", "section": "cooperativismo", "featured": False,
    "title": "Conselho Consultivo fortalece a governanca participativa",
    "subtitle": "",
    "byline": "Governanca",
    "lead": "Mais de 150 casais de conselheiros consultivos se reunem para fortalecer a ligacao entre cooperativa e comunidades.",
    "body": [
      "Mais de 150 casais de conselheiros consultivos, eleitos em seus municipios, se reunem anualmente na sede social da Coprel em Ibiruba para fortalecer a governanca participativa.",
      "Os conselheiros consultivos atuam como ponte entre a cooperativa e as comunidades locais, levando demandas e sugestoes que ajudam a direcionar os investimentos e prioridades da Coprel.",
      "O encontro e uma oportunidade para apresentar os resultados da cooperativa, ouvir as necessidades das comunidades e alinhar as estrategias de atuacao."
    ],
    "quote": None,
    "related": ["assembleia"],
  },
  {
    "id": "subestacao-cruz-alta", "section": "energia", "featured": False,
    "title": "Nova subestacao em Cruz Alta recebe investimento de R$ 40 milhoes",
    "subtitle": "",
    "byline": "Infraestrutura",
    "lead": "A Coprel investe R$ 40 milhoes na construcao de uma nova subestacao em Cruz Alta para atender a crescente demanda da regiao.",
    "body": [
      "A Coprel investe R$ 40 milhoes na construcao de uma nova subestacao em Cruz Alta, municipio estrategico para o atendimento da crescente demanda energetica da regiao.",
      "A nova subestacao tera capacidade para atender o crescimento projetado para os proximos 15 anos, garantindo a qualidade e a confiabilidade do fornecimento de energia na regiao.",
      "O investimento reflete a importancia de Cruz Alta como polo regional de servicos e agronegocio, com demanda crescente por energia eletrica de qualidade.",
      "A obra segue o planejamento de expansao do sistema eletrico da Coprel, aprovado pelos cooperados em assembleia."
    ],
    "quote": None,
    "related": ["investimentos-100mi", "pch-jacui"],
  },
  {
    "id": "lavandas-turismo", "section": "comunidade", "featured": False,
    "title": "Lavandas, turismo e proposito: Caminhos de Lavanda",
    "subtitle": "",
    "byline": "Desenvolvimento Regional",
    "lead": "O projeto Caminhos de Lavanda transforma a paisagem e a economia de municipios da regiao, unindo turismo, agricultura e cooperativismo.",
    "body": [
      "O projeto Caminhos de Lavanda transforma a paisagem e a economia de municipios da regiao norte do Rio Grande do Sul, unindo turismo rural, agricultura familiar e valores cooperativistas.",
      "As plantacoes de lavanda atraem visitantes de todo o estado, gerando renda para as familias rurais e movimentando o comercio local. A energia eletrica de qualidade e a internet por fibra optica da Coprel sao fundamentais para o funcionamento dos empreendimentos turisticos.",
      "O projeto e um exemplo de como a infraestrutura cooperativa impulsiona novas vocacoes economicas nas comunidades atendidas pela Coprel."
    ],
    "quote": {"text": "As lavandas sao bonitas, mas o que faz o projeto funcionar e a infraestrutura.", "author": "Empreendedora rural", "role": "Projeto Caminhos de Lavanda"},
    "related": ["energia-campo", "coprel-ecologia"],
  },
  {
    "id": "maio-amarelo", "section": "comunidade", "featured": False,
    "title": "Maio Amarelo: Coprel na campanha pela seguranca no transito",
    "subtitle": "",
    "byline": "Responsabilidade Social",
    "lead": "A Coprel participa do Maio Amarelo, campanha de conscientizacao sobre seguranca no transito, com acoes educativas para colaboradores e comunidade.",
    "body": [
      "A Coprel participa do Maio Amarelo, campanha mundial de conscientizacao sobre seguranca no transito. A cooperativa promove acoes educativas para colaboradores e comunidade.",
      "As atividades incluem palestras, distribuicao de materiais informativos e acoes nas redes sociais, reforcando a importancia da atencao e do respeito as leis de transito.",
      "A seguranca no transito e uma preocupacao especial da Coprel, cujas equipes de campo percorrem diariamente estradas rurais e urbanas para manutencao da rede eletrica e de telecomunicacoes."
    ],
    "quote": None,
    "related": [],
  },
]

VISUALS = {
    "investimentos-100mi": {"grad":"linear-gradient(135deg,#1B1464 0%,#2d2399 60%,#C5E505 100%)","accent":"#C5E505"},
    "pch-jacui":           {"grad":"linear-gradient(135deg,#0c4a6e 0%,#0284c7 50%,#67e8f9 100%)","accent":"#67e8f9"},
    "sandbox-tarifario":   {"grad":"linear-gradient(135deg,#1B1464 0%,#312e81 50%,#a78bfa 100%)","accent":"#a78bfa"},
    "reajuste-aneel":      {"grad":"linear-gradient(135deg,#1e3a5f 0%,#1B1464 50%,#C5E505 100%)","accent":"#C5E505"},
    "credito-direto":      {"grad":"linear-gradient(135deg,#064e3b 0%,#047857 50%,#34d399 100%)","accent":"#34d399"},
    "golpistas-alerta":    {"grad":"linear-gradient(135deg,#0f172a 0%,#1B1464 60%,#ef4444 100%)","accent":"#ef4444"},
    "coprel-cast":         {"grad":"linear-gradient(135deg,#1B1464 0%,#7c3aed 50%,#C5E505 100%)","accent":"#C5E505"},
    "yotta-telecom":       {"grad":"linear-gradient(135deg,#0d0b3e 0%,#1B1464 50%,#06b6d4 100%)","accent":"#06b6d4"},
    "novas-lojas":         {"grad":"linear-gradient(135deg,#854d0e 0%,#d97706 50%,#fbbf24 100%)","accent":"#fbbf24"},
    "energia-campo":       {"grad":"linear-gradient(135deg,#064e3b 0%,#059669 50%,#a3e635 100%)","accent":"#a3e635"},
    "escolas-conectadas":  {"grad":"linear-gradient(135deg,#1e3a5f 0%,#0ea5e9 50%,#7dd3fc 100%)","accent":"#7dd3fc"},
    "coprel-ecologia":     {"grad":"linear-gradient(135deg,#064e3b 0%,#059669 50%,#bbf7d0 100%)","accent":"#bbf7d0"},
    "auxilio-peculio":     {"grad":"linear-gradient(135deg,#1B1464 0%,#312e81 50%,#C5E505 100%)","accent":"#C5E505"},
    "assembleia":          {"grad":"linear-gradient(135deg,#1B1464 0%,#1e3a5f 50%,#94a3b8 100%)","accent":"#94a3b8"},
    "conselho-consultivo": {"grad":"linear-gradient(135deg,#1B1464 0%,#4338ca 50%,#818cf8 100%)","accent":"#818cf8"},
    "subestacao-cruz-alta":{"grad":"linear-gradient(135deg,#0d0b3e 0%,#1B1464 60%,#f59e0b 100%)","accent":"#f59e0b"},
    "lavandas-turismo":    {"grad":"linear-gradient(135deg,#581c87 0%,#9333ea 50%,#d8b4fe 100%)","accent":"#d8b4fe"},
    "maio-amarelo":        {"grad":"linear-gradient(135deg,#854d0e 0%,#d97706 50%,#fde047 100%)","accent":"#fde047"},
}

# Section label map for rendering
SEC_LABELS = {
    "energia": "ENERGIA",
    "telecom": "TELECOM",
    "comunidade": "COMUNIDADE",
    "cooperativismo": "COOPERATIVISMO",
    "capa": "DESTAQUE",
}

def art_to_js(a):
    vis = VISUALS.get(a["id"], {})
    # Build bodyHtml from body paragraphs
    body_html = "".join(f"<p>{p}</p>" for p in a["body"])

    obj = {
        "id": a["id"],
        "title": a["title"],
        "subtitle": a.get("subtitle", ""),
        "byline": a["byline"],
        "section": a["section"],
        "lead": a["lead"],
        "bodyHtml": body_html,
        "status": "published",
        "featured": a.get("featured", False),
        "grad": vis.get("grad", "linear-gradient(135deg,#1B1464,#2d2399)"),
        "accent": vis.get("accent", "#C5E505"),
        "secLabel": SEC_LABELS.get(a["section"], a["section"].upper()),
        "quote": a.get("quote"),
        "related": a.get("related", []),
    }
    return obj

samples = [art_to_js(a) for a in ARTICLES]

# Output as JS
js = "var SAMPLES = " + json.dumps(samples, ensure_ascii=False, indent=None, separators=(',',':')) + ";\n"

with open("/home/claude/jornal.coprel/samples_gen.js", "w") as f:
    f.write(js)

print(f"Generated {len(samples)} articles")
print(f"JS size: {len(js)} bytes")
