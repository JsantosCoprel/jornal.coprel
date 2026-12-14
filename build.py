#!/usr/bin/env python3
"""Build script for Jornal Coprel - Complete digital newspaper."""
import json, pathlib

HERE = pathlib.Path(__file__).parent
logo_b64 = (HERE / "logo_b64.txt").read_text().strip()
cw_json  = (HERE / "cw_data.json").read_text().strip()

# Brand
NAVY  = "#1B1464"
LIME  = "#C5E505"
PAPER = "#FAF7F0"
INK   = "#1a1a1a"
edition_date = "14 de Dezembro de 2026"
edition_num  = "Edição Nº 01"

CSS = r"""
*,*::before,*::after{box-sizing:border-box;margin:0;padding:0}
:root{
  --navy:#1B1464;--lime:#C5E505;--paper:#FAF7F0;--ink:#1a1a1a;
  --bg:#EFEBE0;--rule:#C4B9A3;--link:#1B1464;
  --serif:'Playfair Display',Georgia,serif;
  --body:'Libre Baskerville',Georgia,serif;
  --sans:'Montserrat',Arial,sans-serif;
}
html{font-size:16px;scroll-behavior:smooth}
body{background:var(--bg);color:var(--ink);font-family:var(--body);line-height:1.65;-webkit-font-smoothing:antialiased}
.accent-bar{height:6px;background:linear-gradient(90deg,var(--navy) 60%,var(--lime) 60%)}
.newspaper{max-width:1100px;margin:0 auto;background:var(--paper);box-shadow:0 2px 24px rgba(0,0,0,.12);border-left:3px solid var(--navy);border-right:3px solid var(--navy);border-bottom:3px solid var(--navy)}
.masthead{padding:1.2rem 2rem;text-align:center;border-bottom:3px double var(--navy)}
.masthead-top{display:flex;align-items:center;justify-content:center;gap:1rem;flex-wrap:wrap}
.logo-pill{background:var(--navy);border-radius:10px;padding:8px 12px;display:inline-flex;align-items:center}
.logo-pill img{height:52px;width:auto}
.masthead h1{font-family:var(--serif);font-size:2.8rem;font-weight:900;color:var(--navy);letter-spacing:.04em;line-height:1.1}
.masthead-sub{font-family:var(--sans);font-size:.7rem;color:#666;letter-spacing:.15em;text-transform:uppercase;margin-top:.3rem}
.masthead-rule{height:2px;background:var(--navy);margin:.6rem 0}
.masthead-meta{display:flex;justify-content:space-between;align-items:center;font-family:var(--sans);font-size:.72rem;color:#555;flex-wrap:wrap;gap:.3rem}
.masthead-meta .edition{font-weight:700;color:var(--navy)}
.nav-bar{display:flex;flex-wrap:wrap;border-bottom:2px solid var(--navy);background:var(--paper)}
.nav-bar button{flex:1;min-width:100px;padding:.7rem .4rem;font-family:var(--sans);font-size:.72rem;font-weight:600;text-transform:uppercase;letter-spacing:.1em;border:none;background:transparent;color:#555;cursor:pointer;transition:all .2s;border-bottom:3px solid transparent}
.nav-bar button:hover{color:var(--navy);background:rgba(27,20,100,.04)}
.nav-bar button.active{color:var(--navy);border-bottom-color:var(--lime);background:rgba(197,229,5,.08)}
.page{display:none;padding:1.5rem 2rem 2rem;animation:fadeIn .3s ease}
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
.lead-story h2{font-size:2.2rem;margin-bottom:.3rem}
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
.stats-row{display:flex;flex-wrap:wrap;gap:1rem;margin:1rem 0}
.stat-box{flex:1;min-width:120px;text-align:center;padding:.8rem;background:rgba(27,20,100,.03);border-radius:4px}
.stat-box .num{font-family:var(--serif);font-size:1.6rem;font-weight:900;color:var(--navy)}
.stat-box .label{font-family:var(--sans);font-size:.65rem;color:#666;text-transform:uppercase;letter-spacing:.08em;margin-top:.1rem}
.cw-wrap{max-width:520px;margin:0 auto}
.cw-grid{display:inline-grid;gap:1px;background:var(--navy);border:2px solid var(--navy);margin-bottom:1rem}
.cw-cell{width:32px;height:32px;position:relative;background:#fff}
.cw-cell.black{background:var(--navy)}
.cw-cell input{width:100%;height:100%;border:none;text-align:center;font-family:var(--sans);font-size:.85rem;font-weight:700;text-transform:uppercase;background:transparent;color:var(--ink);outline:none}
.cw-cell input:focus{background:rgba(197,229,5,.3)}
.cw-cell .cw-num{position:absolute;top:1px;left:2px;font-size:.5rem;font-weight:700;color:var(--navy);pointer-events:none;z-index:1}
.cw-cell.highlight{background:rgba(197,229,5,.18)}
.cw-cell.active-cell{background:rgba(197,229,5,.45)}
.cw-cell.correct input{color:#2a7d2a}
.cw-cell.wrong input{color:#c33}
.cw-clues{columns:2;column-gap:1.5rem;font-size:.8rem;line-height:1.5}
.cw-clues h4{font-family:var(--sans);font-size:.72rem;font-weight:700;color:var(--navy);text-transform:uppercase;letter-spacing:.1em;margin:.8rem 0 .3rem;break-after:avoid}
.cw-clues li{margin-bottom:.2rem;cursor:pointer;padding:2px 4px;border-radius:3px;list-style-position:inside}
.cw-clues li:hover{background:rgba(27,20,100,.06)}
.cw-btns{display:flex;flex-wrap:wrap;gap:.5rem;margin-top:.8rem}
.cw-btns button{font-family:var(--sans);font-size:.7rem;font-weight:600;padding:.4rem .9rem;border:1px solid var(--navy);background:transparent;color:var(--navy);border-radius:4px;cursor:pointer;transition:all .15s}
.cw-btns button:hover{background:var(--navy);color:#fff}
.newspaper-footer{background:var(--navy);color:#ddd;padding:1.5rem 2rem;font-family:var(--sans);font-size:.72rem;text-align:center;line-height:1.6}
.newspaper-footer a{color:var(--lime);text-decoration:none}
.newspaper-footer .footer-brand{font-size:1rem;font-weight:700;color:#fff;margin-bottom:.3rem}
.dark-toggle{position:fixed;bottom:1rem;right:1rem;width:40px;height:40px;border-radius:50%;border:2px solid var(--navy);background:var(--paper);color:var(--navy);font-size:1.1rem;cursor:pointer;z-index:99;display:flex;align-items:center;justify-content:center;box-shadow:0 2px 8px rgba(0,0,0,.15);transition:all .2s}
.dark-toggle:hover{background:var(--navy);color:var(--lime)}
body.dark{--paper:#262520;--bg:#1a1915;--ink:#d9d4c8;--rule:#444;--link:#a0c4ff}
body.dark .newspaper{box-shadow:0 2px 24px rgba(0,0,0,.4);border-color:#333}
body.dark .masthead h1{color:#ccc}
body.dark .nav-bar button{color:#999}
body.dark .nav-bar button.active{color:var(--lime);background:rgba(197,229,5,.06)}
body.dark h2.section-title{color:#ccc}
body.dark .info-box{background:rgba(255,255,255,.04)}
body.dark .stat-box{background:rgba(255,255,255,.04)}
body.dark .stat-box .num{color:var(--lime)}
body.dark .stat-box .label{color:#aaa}
body.dark .pull-quote p{color:var(--lime)}
body.dark .pull-quote cite{color:#aaa}
body.dark .info-box{border-left-color:var(--lime)}
body.dark .info-box h4{color:var(--lime)}
body.dark .info-box p,body.dark .info-box li{color:#bbb}
body.dark .sidebar-item h4{color:#ccc}
body.dark .sidebar-item p{color:#999}
body.dark h3.article-title{color:#d9d4c8}
body.dark h4.sub-title{color:var(--lime);border-bottom-color:#444}
body.dark .byline{color:#777}
body.dark .article-body{color:#c5c0b5}
body.dark .lead-subtitle{color:#999}
body.dark .masthead-meta{color:#888}
body.dark .masthead-meta .edition{color:var(--lime)}
body.dark .masthead-sub{color:#888}
body.dark .masthead-rule{background:#444}
body.dark .masthead{border-bottom-color:#444}
body.dark .nav-bar{border-bottom-color:#444}
body.dark .cw-cell input{color:#d9d4c8}
body.dark .cw-cell .cw-num{color:var(--lime)}
body.dark .cw-btns button{border-color:var(--lime);color:var(--lime)}
body.dark .cw-btns button:hover{background:var(--lime);color:var(--navy)}
body.dark .accent-bar{opacity:.7}
body.dark .section-illust{opacity:.7}
.section-illust{display:flex;align-items:center;justify-content:center;padding:1.2rem;margin-bottom:1rem;border-radius:8px;background:linear-gradient(135deg,rgba(27,20,100,.06) 0%,rgba(197,229,5,.08) 100%)}
.section-illust svg{max-width:100%;height:auto}
.img-placeholder{width:100%;aspect-ratio:16/9;border-radius:6px;display:flex;align-items:center;justify-content:center;font-family:var(--sans);font-size:.7rem;color:#888;overflow:hidden;position:relative}
.img-placeholder.energia{background:linear-gradient(135deg,#1B1464 0%,#2d2399 40%,#C5E505 100%)}
.img-placeholder.telecom{background:linear-gradient(135deg,#0d0b3e 0%,#1B1464 50%,#00b4d8 100%)}
.img-placeholder.comunidade{background:linear-gradient(135deg,#1B1464 0%,#4a3fb5 50%,#C5E505 100%)}
.img-placeholder.inovacao{background:linear-gradient(135deg,#0a0832 0%,#1B1464 40%,#00d4aa 100%)}
.img-placeholder span{color:rgba(255,255,255,.85);font-size:.85rem;font-weight:600;text-shadow:0 1px 4px rgba(0,0,0,.4);z-index:1;text-align:center;padding:.5rem}
body.dark .img-placeholder{opacity:.85}
body.dark .dark-toggle{border-color:#666;background:var(--paper);color:var(--lime)}
@media(max-width:768px){
  .newspaper{border-left:none;border-right:none;box-shadow:none}
  .masthead{padding:1rem}
  .masthead h1{font-size:1.8rem}
  .page{padding:1rem}
  .cols-2,.cols-3{columns:1}
  .grid-2,.grid-3,.grid-23{grid-template-columns:1fr}
  .sidebar{border-left:none;padding-left:0;border-top:2px solid var(--navy);padding-top:1rem;margin-top:1rem}
  .lead-story h2{font-size:1.5rem}
  .nav-bar button{min-width:70px;padding:.6rem .3rem;font-size:.62rem}
  .cw-cell{width:26px;height:26px}
  .cw-cell input{font-size:.7rem}
  .cw-clues{columns:1}
  .stats-row{gap:.5rem}
  .stat-box{min-width:80px;padding:.5rem}
  .stat-box .num{font-size:1.2rem}
  .pull-quote p{font-size:.95rem}
  .drop-cap::first-letter{font-size:2.6rem}
  h2.section-title{font-size:1.5rem}
}
@media(max-width:480px){
  .masthead h1{font-size:1.4rem}
  .masthead-meta{flex-direction:column;text-align:center}
  .nav-bar{overflow-x:auto;flex-wrap:nowrap;-webkit-overflow-scrolling:touch}
  .nav-bar button{flex:0 0 auto;white-space:nowrap}
  .cw-cell{width:22px;height:22px}
  .cw-cell input{font-size:.6rem}
  .cw-cell .cw-num{font-size:.4rem}
}
"""

HTML_BODY = """
<div class="accent-bar"></div>
<div class="newspaper">
  <header class="masthead">
    <div class="masthead-top">
      <div class="logo-pill"><img src="{logo}" alt="Coprel"></div>
      <div>
        <h1>JORNAL COPREL</h1>
        <div class="masthead-sub">Energia, Telecom e Cooperativismo em destaque</div>
      </div>
    </div>
    <div class="masthead-rule"></div>
    <div class="masthead-meta">
      <span class="edition">{edition}</span>
      <span>{date}</span>
      <span>Ibirubá, RS</span>
      <span>coprel.com.br</span>
    </div>
  </header>
  <nav class="nav-bar" id="nav">
    <button class="active" data-page="capa">Capa</button>
    <button data-page="energia">Energia</button>
    <button data-page="telecom">Telecom</button>
    <button data-page="comunidade">Comunidade</button>
    <button data-page="inovacao">Inovação</button>
    <button data-page="cruzadas">Cruzadas</button>
  </nav>

  <!-- CAPA -->
  <section class="page active" id="page-capa">
    <div class="lead-story">
      <h2 class="section-title">Coprel apresenta nova identidade visual e reforça conexão com o cooperado</h2>
      <div class="lead-subtitle">Nova marca foi revelada em evento com conselheiros e imprensa na sede social em Ibirubá, no dia 24 de novembro</div>
      <div class="byline">Redação Jornal Coprel</div>
      <div class="img-placeholder energia" style="margin-bottom:1rem"><span>Nova identidade visual da Coprel</span></div>
      <div class="article-body cols-3">
        <p class="drop-cap">Com um espírito de evolução permanente, a Coprel reafirmou seu compromisso com a inovação ao apresentar sua nova identidade visual e verbal em um evento marcante na sede social em Ibirubá. A apresentação reuniu mais de 150 casais de conselheiros consultivos de toda a área de atuação da cooperativa, além de representantes da imprensa regional.</p>
        <p>O evento deu sequência ao processo iniciado no dia anterior, quando os 442 colaboradores da cooperativa conheceram em primeira mão a nova marca. A coordenadora de Comunicação e Marketing, Raquel Lazzarotto, apresentou a identidade visual e verbal completa, acompanhada de materiais em áudio, vídeo e peças gráficas.</p>
        <p>A nova marca transmite a personalidade da Coprel: confiável, experiente e determinada, com um tom claro, cordial e engajador. A identidade engloba todo o conjunto de serviços da cooperativa, com suas três submarcas: Coprel Energia, Coprel Telecom e Coprel Soluções.</p>
        <p>Fundada em 1968, a Coprel atende mais de 60 mil associados em mais de 70 municípios do norte e nordeste do Rio Grande do Sul, sendo referência nacional em cooperativismo de infraestrutura.</p>
      </div>
    </div>
    <div class="grid-23">
      <div>
        <div class="article-card">
          <h3 class="article-title">Cooperativas gaúchas realizam leilão conjunto para compra de energia</h3>
          <div class="byline">Mercado de Energia</div>
          <div class="article-body">
            <p>A atuação conjunta das cooperativas gaúchas ganhou uma nova frente no mercado de energia. O Leilão de Compra de Energia Elétrica nº 02/2026 reúne Coprel, Cooperluz, Cermissões, Certhil e Creral como compradoras, buscando contratação de energia para atendimento dos seus mercados entre setembro e dezembro de 2026.</p>
            <p>O edital contempla cinco produtos independentes e estabelece uma estrutura conjunta para a realização da sessão eletrônica, demonstrando a força da intercooperação no setor elétrico gaúcho.</p>
          </div>
        </div>
        <div class="article-card">
          <h3 class="article-title">Coprel prevê mais de R$ 193 milhões em investimentos</h3>
          <div class="byline">Desenvolvimento Regional</div>
          <div class="article-body">
            <p>Com sede em Ibirubá e atendendo a 72 cidades do Rio Grande do Sul, a Coprel estima investimentos de aproximadamente R$ 193,5 milhões. Os valores são validados pelos conselhos da cooperativa, reforçando o modelo de governança participativa. Na Coprel Geração, o destaque é a conclusão das obras da PCH Santo Antônio do Jacuí.</p>
          </div>
        </div>
      </div>
      <div class="sidebar">
        <h4 class="sub-title">Em destaque</h4>
        <div class="sidebar-item">
          <h4>LINKA: Coprel inicia implementação do SAP</h4>
          <p>O projeto LINKA marca uma nova fase de operação da cooperativa com a implementação do ERP SAP S/4HANA, um movimento estratégico de transformação digital.</p>
        </div>
        <div class="sidebar-item">
          <h4>Tarifa da Coprel tem redução de 3,06%</h4>
          <p>A ANEEL aprovou redução média de 3,06% nas tarifas da Coprel, que atende a 51,3 mil consumidores no RS.</p>
        </div>
        <div class="sidebar-item">
          <h4>Mateus Stefanello na Jornada de Inovação</h4>
          <p>O diretor reforçou o compromisso da Coprel com energia limpa e inovação para o desenvolvimento regional.</p>
        </div>
        <div class="sidebar-item">
          <h4>Conexão do Bem: 8ª edição</h4>
          <p>Campanha solidária da Coprel Telecom beneficia entidades assistenciais na área de atuação da cooperativa.</p>
        </div>
      </div>
    </div>
  </section>

  <!-- ENERGIA -->
  <section class="page" id="page-energia">
    <h2 class="section-title">Energia</h2>
    <div class="masthead-rule"></div>
    <div class="section-illust">
      <svg viewBox="0 0 600 120" xmlns="http://www.w3.org/2000/svg"><defs><linearGradient id="eg" x1="0" y1="0" x2="1" y2="1"><stop offset="0%" stop-color="#1B1464" stop-opacity=".12"/><stop offset="100%" stop-color="#C5E505" stop-opacity=".15"/></linearGradient></defs><rect width="600" height="120" fill="url(#eg)" rx="8"/><g transform="translate(40,20)" fill="none" stroke="#1B1464" stroke-width="2" opacity=".6"><circle cx="40" cy="40" r="30"/><path d="M40 15v50M15 40h50" stroke-width="2.5"/><path d="M40 10l3 8h-6z" fill="#C5E505" stroke="none"/></g><g transform="translate(160,25)" fill="none" stroke="#1B1464" stroke-width="1.8" opacity=".5"><rect x="0" y="20" width="60" height="40" rx="3"/><path d="M10 20V10h40v10"/><line x1="30" y1="30" x2="30" y2="50"/><circle cx="30" cy="40" r="6" fill="#C5E505" fill-opacity=".4"/></g><g transform="translate(280,15)" fill="none" stroke="#1B1464" stroke-width="1.5" opacity=".5"><path d="M0 80L20 30 40 60 60 20 80 50 100 10" stroke-width="2"/><circle cx="60" cy="20" r="15" fill="#C5E505" fill-opacity=".3" stroke="none"/><path d="M55 15l10 0-5 10z" fill="#1B1464" fill-opacity=".4" stroke="none"/></g><text x="430" y="55" font-family="Playfair Display,serif" font-size="14" fill="#1B1464" opacity=".45" font-weight="700">Energia que transforma</text><text x="430" y="78" font-family="Montserrat,sans-serif" font-size="10" fill="#666" opacity=".5">Cooperativismo em geração e distribuição</text></svg>
    </div>
    <div class="grid-23" style="margin-top:1rem">
      <div>
        <div class="article-card">
          <h3 class="article-title">Cooperativas expandem geração própria e alcançam 711 MW no Brasil</h3>
          <div class="byline">Setor Elétrico Cooperativo</div>
          <div class="article-body cols-2">
            <p class="drop-cap">O cooperativismo brasileiro consolida sua presença no setor elétrico. Um levantamento identificou 1.017 cooperativas com geração própria de eletricidade, 111 a mais que em 2024, distribuídas em 6.503 empreendimentos pelo país. Ao longo de 2026, novos investimentos ampliaram essa infraestrutura.</p>
            <p>As perspectivas de crescimento da geração distribuída aparecem no Plano Decenal de Expansão de Energia 2036, sinalizando o papel cada vez mais relevante das cooperativas na matriz energética nacional.</p>
            <p>Iniciativas de geração a partir de resíduos agroindustriais demonstraram resultados econômicos associados à utilização de fontes renováveis, com benefícios equivalentes a milhões de reais em economia de eletricidade.</p>
          </div>
        </div>
        <div class="article-card">
          <h3 class="article-title">PCH Santo Antônio do Jacuí: nova usina reforça geração da Coprel</h3>
          <div class="byline">Coprel Geração</div>
          <div class="article-body">
            <p>A Coprel avança na conclusão das obras da PCH Santo Antônio do Jacuí, ampliando o parque de 12 pequenas centrais hidrelétricas. O investimento reforça a estratégia de diversificação da matriz de geração, que combina fontes hídricas com projetos em energias renováveis.</p>
            <p>A cooperativa coloca sua expertise à disposição de empresas e consumidores que, com a abertura do mercado livre, passam a ter o direito de escolher de quem comprar energia.</p>
          </div>
        </div>
      </div>
      <div class="sidebar">
        <h4 class="sub-title">Energia em números</h4>
        <div class="info-box">
          <h4>Coprel em dados</h4>
          <ul>
            <li>12 Pequenas Centrais Hidrelétricas</li>
            <li>51,3 mil consumidores atendidos</li>
            <li>72 municípios de atuação</li>
            <li>Fundação: 1968</li>
            <li>3 submarcas: Energia, Telecom e Soluções</li>
          </ul>
        </div>
        <div class="sidebar-item">
          <h4>Energia solar cresce no RS</h4>
          <p>Todos os municípios gaúchos já possuem instalações fotovoltaicas de geração distribuída. O RS é o 4º maior produtor de energia solar do Brasil.</p>
        </div>
        <div class="sidebar-item">
          <h4>Reforma Tributária e o setor</h4>
          <p>Cooperativas se preparam para o IBS e CBS, novos tributos que substituirão os atuais a partir de 2027.</p>
        </div>
      </div>
    </div>
    <div class="pull-quote">
      <p>"Inovação e energia limpa para impulsionar o desenvolvimento regional"</p>
      <cite>Mateus Stefanello, diretor da Coprel, na Jornada Nacional de Inovação da Indústria</cite>
    </div>
    <div class="article-card">
      <h3 class="article-title">Cooperativas de infraestrutura são referência em distribuição de energia e internet</h3>
      <div class="byline">Cooperativismo Gaúcho</div>
      <div class="article-body cols-2">
        <p>As cooperativas de distribuição de energia atuam na zona rural de 369 municípios gaúchos, alcançando 75% do estado e beneficiando diretamente mais de 1 milhão de pessoas. Com 72 sedes municipais, essas cooperativas são o alicerce da infraestrutura no interior do Rio Grande do Sul.</p>
        <p>A relevância dos serviços motivou visitas técnicas de coordenadores nacionais, que destacaram a preocupação das cooperativas com os anseios dos cooperados e a qualidade dos serviços prestados nas comunidades rurais.</p>
      </div>
    </div>
  </section>

  <!-- TELECOM -->
  <section class="page" id="page-telecom">
    <h2 class="section-title">Telecom</h2>
    <div class="masthead-rule"></div>
    <div class="section-illust">
      <svg viewBox="0 0 600 120" xmlns="http://www.w3.org/2000/svg"><defs><linearGradient id="tg" x1="0" y1="0" x2="1" y2="1"><stop offset="0%" stop-color="#0d0b3e" stop-opacity=".12"/><stop offset="100%" stop-color="#00b4d8" stop-opacity=".12"/></linearGradient></defs><rect width="600" height="120" fill="url(#tg)" rx="8"/><g transform="translate(30,20)" fill="none" stroke="#1B1464" stroke-width="1.8" opacity=".5"><path d="M40 80V30"/><path d="M20 30h40" stroke-width="2.5"/><path d="M25 30l15-20 15 20" fill="#00b4d8" fill-opacity=".2" stroke="#1B1464"/><circle cx="40" cy="15" r="4" fill="#C5E505"/></g><g transform="translate(140,30)" fill="none" stroke="#1B1464" stroke-width="1.5" opacity=".45"><rect width="70" height="45" rx="5"/><line x1="10" y1="55" x2="60" y2="55" stroke-width="1"/><circle cx="35" cy="22" r="3" fill="#00b4d8" fill-opacity=".5"/><path d="M20 35h30" stroke-dasharray="3,2"/></g><g transform="translate(270,20)" fill="none" stroke="#00b4d8" stroke-width="1.5" opacity=".4"><path d="M0 40Q30 0 60 40T120 40" stroke-width="2"/><path d="M0 55Q30 15 60 55T120 55" stroke-width="1.5"/><path d="M0 70Q30 30 60 70T120 70" stroke-width="1"/></g><text x="430" y="55" font-family="Playfair Display,serif" font-size="14" fill="#1B1464" opacity=".45" font-weight="700">Fibra que conecta</text><text x="430" y="78" font-family="Montserrat,sans-serif" font-size="10" fill="#666" opacity=".5">Internet de alta velocidade para todos</text></svg>
    </div>
    <div class="lead-story" style="margin-top:1rem">
      <h3 class="article-title" style="font-size:1.6rem">Tapejara recebe 288 quilômetros de fibra óptica com investimento de R$ 4 milhões</h3>
      <div class="lead-subtitle">Programa Conecta Tapejara leva internet de alta velocidade ao meio rural, em parceria entre Coprel Telecom e Prefeitura</div>
      <div class="byline">Expansão Rural</div>
      <div class="img-placeholder telecom" style="margin-bottom:1rem"><span>Fibra óptica no interior de Tapejara</span></div>
      <div class="article-body cols-2">
        <p class="drop-cap">Em parceria com a Prefeitura de Tapejara, a Coprel Telecom oficializou a chegada da internet de fibra óptica de alta velocidade ao meio rural do município. O programa Conecta Tapejara contou com investimento conjunto de R$ 4 milhões, sendo R$ 2 milhões do município e R$ 2 milhões da cooperativa.</p>
        <p>A Coprel Telecom é a operadora com melhor velocidade média em Tapejara, atingindo 187,37 Mbps segundo rankings independentes. A expansão rural é um dos pilares da atuação da cooperativa, que aproveita a sinergia com a rede de distribuição de energia para levar conectividade a regiões de difícil acesso.</p>
      </div>
    </div>
    <div class="grid-2">
      <div class="article-card">
        <h3 class="article-title">Parceria estratégica com Algar Telecom amplia capacidade de rede</h3>
        <div class="byline">Infraestrutura</div>
        <div class="article-body">
          <p>As operadoras regionais Algar Telecom e Coprel Telecom firmaram parceria para aumentar a capacidade de rede de fibra óptica na região Sul. A Algar fornecerá transporte de dados através de tecnologia DWDM, que otimiza o uso da fibra óptica.</p>
          <p>Enquanto a Coprel Telecom atua nas regiões norte e nordeste do RS, a Algar está presente em mais de 350 cidades em 16 estados, criando uma rede complementar de grande alcance.</p>
        </div>
      </div>
      <div class="article-card">
        <h3 class="article-title">BNDES aprova R$ 32 milhões do Fust para Coprel Telecom</h3>
        <div class="byline">Inclusão Digital</div>
        <div class="article-body">
          <p>O BNDES aprovou financiamento de R$ 32 milhões para a Coprel Telecom levar banda larga a áreas rurais no Rio Grande do Sul. O projeto prevê a construção de 410 km de rede de fibra óptica para escolas e 82 km de rede de alta capacidade.</p>
          <p>O investimento promoverá a expansão dos serviços de internet de alta velocidade para produtores rurais e levará conectividade para mais de 4.700 alunos.</p>
        </div>
      </div>
    </div>
    <div class="info-box">
      <h4>Coprel Telecom: dicas de conexão</h4>
      <ul>
        <li>Posicione o modem/roteador em local central e elevado da casa</li>
        <li>Evite obstáculos como paredes grossas e espelhos entre o roteador e seus dispositivos</li>
        <li>Para casas grandes, considere um sistema mesh (Wi-Fi 6) para cobertura completa</li>
        <li>Reinicie o modem periodicamente para melhor desempenho</li>
        <li>Proteja sua rede com senha forte e ative a criptografia WPA3</li>
      </ul>
    </div>
    <div class="grid-2" style="margin-top:1rem">
      <div class="article-card">
        <h3 class="article-title">Universalização da fibra em Não-Me-Toque</h3>
        <div class="byline">Inclusão Digital</div>
        <div class="article-body">
          <p>A Coprel Telecom avança na universalização da internet de fibra óptica em Não-Me-Toque, levando conectividade de alta velocidade a toda a área urbana e rural do município.</p>
        </div>
      </div>
      <div class="article-card">
        <h3 class="article-title">Watch TV: TV por assinatura via fibra</h3>
        <div class="byline">Novos Serviços</div>
        <div class="article-body">
          <p>A Coprel Telecom amplia seu portfólio com a Watch TV, serviço de TV por assinatura transmitido pela mesma rede de fibra óptica que entrega internet de alta velocidade. O serviço oferece canais ao vivo e conteúdo sob demanda.</p>
        </div>
      </div>
    </div>
  </section>

  <!-- COMUNIDADE -->
  <section class="page" id="page-comunidade">
    <h2 class="section-title">Comunidade</h2>
    <div class="masthead-rule"></div>
    <div class="section-illust">
      <svg viewBox="0 0 600 120" xmlns="http://www.w3.org/2000/svg"><defs><linearGradient id="cg" x1="0" y1="0" x2="1" y2="1"><stop offset="0%" stop-color="#1B1464" stop-opacity=".1"/><stop offset="100%" stop-color="#C5E505" stop-opacity=".12"/></linearGradient></defs><rect width="600" height="120" fill="url(#cg)" rx="8"/><g transform="translate(40,25)" fill="none" stroke="#1B1464" stroke-width="1.8" opacity=".5"><circle cx="30" cy="20" r="12"/><circle cx="30" cy="20" r="6" fill="#C5E505" fill-opacity=".3"/><path d="M15 50Q15 35 30 35Q45 35 45 50"/><circle cx="65" cy="25" r="9"/><path d="M53 48Q53 38 65 38Q77 38 77 48"/></g><g transform="translate(170,20)" fill="none" stroke="#1B1464" stroke-width="1.5" opacity=".45"><path d="M40 0l8 25H32z" fill="#C5E505" fill-opacity=".2"/><rect x="20" y="25" width="40" height="50" rx="2"/><rect x="30" y="35" width="20" height="15" fill="none"/><line x1="40" y1="50" x2="40" y2="75"/></g><g transform="translate(290,30)" fill="none" stroke="#1B1464" stroke-width="1.5" opacity=".4"><circle cx="40" cy="30" r="28" stroke-dasharray="4,3"/><path d="M25 30l10 10 20-20" stroke="#C5E505" stroke-width="2.5"/></g><text x="420" y="55" font-family="Playfair Display,serif" font-size="14" fill="#1B1464" opacity=".45" font-weight="700">Cooperativismo em ação</text><text x="420" y="78" font-family="Montserrat,sans-serif" font-size="10" fill="#666" opacity=".5">Compromisso com a comunidade local</text></svg>
    </div>
    <div class="article-card" style="margin-top:1rem">
      <h3 class="article-title">Conexão do Bem chega à 8ª edição e mobiliza entidades da região</h3>
      <div class="byline">Responsabilidade Social</div>
      <div class="img-placeholder comunidade" style="margin-bottom:1rem"><span>Conexão do Bem - 8ª edição</span></div>
      <div class="article-body cols-2">
        <p class="drop-cap">A campanha Conexão do Bem da Coprel Telecom chega à sua 8ª edição, consolidando-se como uma das principais ações solidárias da cooperativa. A iniciativa beneficia entidades assistenciais nas comunidades atendidas pela Coprel, mobilizando cooperados e colaboradores em torno de causas sociais.</p>
        <p>Desde sua primeira edição em 2020, a campanha já apoiou dezenas de entidades na região norte e nordeste do Rio Grande do Sul, reforçando o princípio cooperativista de interesse pela comunidade.</p>
      </div>
    </div>
    <div class="grid-3">
      <div class="article-card">
        <h3 class="article-title">Governança participativa: o diferencial cooperativo</h3>
        <div class="byline">Cooperativismo</div>
        <div class="article-body">
          <p>O modelo de governança da Coprel se destaca pela participação ativa dos cooperados nas decisões estratégicas. Mais de 150 casais de conselheiros consultivos, eleitos em seus municípios, se reúnem anualmente em Ibirubá.</p>
        </div>
      </div>
      <div class="article-card">
        <h3 class="article-title">Flash Black: promoção especial da Coprel Telecom</h3>
        <div class="byline">Promoções</div>
        <div class="article-body">
          <p>A Coprel Telecom encerrou com sucesso a campanha Flash Black, promoção especial que ofereceu condições diferenciadas para clientes, com sorteios semanais e benefícios exclusivos.</p>
        </div>
      </div>
      <div class="article-card">
        <h3 class="article-title">Virada Prime: conexão que reúne a família</h3>
        <div class="byline">Fim de Ano</div>
        <div class="article-body">
          <p>A Coprel Telecom apresentou a Virada Prime, campanha de fim de ano que reforça a importância da conexão para reunir quem você ama, com ofertas especiais em planos de internet.</p>
        </div>
      </div>
    </div>
    <div class="pull-quote">
      <p>"A cooperativa se preocupa com os anseios dos cooperados, isso é o que diferencia o modelo cooperativista"</p>
      <cite>Impressões de visitantes técnicos em cooperativas gaúchas de infraestrutura</cite>
    </div>
    <div class="info-box">
      <h4>Coluna do Cooperado</h4>
      <p>Ser cooperado é mais do que ser cliente. É ser dono de uma das maiores cooperativas de infraestrutura do Brasil. A Coprel existe para servir seus associados, e cada voto na assembleia fortalece esse compromisso. Participe, opine e construa o futuro da sua cooperativa. Sua energia faz a diferença.</p>
    </div>
    <div class="grid-2" style="margin-top:1rem">
      <div class="article-card">
        <h3 class="article-title">Intercooperação com Cerfox fortalece serviços no interior</h3>
        <div class="byline">Parcerias</div>
        <div class="article-body">
          <p>A Coprel firmou acordo de intercooperação com a Cerfox, ampliando o alcance dos serviços de telecomunicações em comunidades rurais. A parceria exemplifica como o sistema cooperativo pode unir forças.</p>
        </div>
      </div>
      <div class="article-card">
        <h3 class="article-title">Proteja seu celular: dicas de segurança digital</h3>
        <div class="byline">Tecnologia e Segurança</div>
        <div class="article-body">
          <p>Mantenha o sistema atualizado, use senha forte e biometria, ative a verificação em duas etapas, não clique em links desconhecidos e anote o IMEI do aparelho para bloqueio em caso de perda.</p>
        </div>
      </div>
    </div>
  </section>

  <!-- INOVAÇÃO -->
  <section class="page" id="page-inovacao">
    <h2 class="section-title">Inovação e Tecnologia</h2>
    <div class="masthead-rule"></div>
    <div class="section-illust">
      <svg viewBox="0 0 600 120" xmlns="http://www.w3.org/2000/svg"><defs><linearGradient id="ig" x1="0" y1="0" x2="1" y2="1"><stop offset="0%" stop-color="#0a0832" stop-opacity=".1"/><stop offset="100%" stop-color="#00d4aa" stop-opacity=".12"/></linearGradient></defs><rect width="600" height="120" fill="url(#ig)" rx="8"/><g transform="translate(30,20)" fill="none" stroke="#1B1464" stroke-width="1.8" opacity=".5"><rect x="10" y="10" width="60" height="45" rx="4"/><line x1="10" y1="55" x2="70" y2="55"/><rect x="25" y="58" width="30" height="5" rx="2"/><circle cx="40" cy="32" r="8" fill="#00d4aa" fill-opacity=".25"/><path d="M36 32l3 3 6-6" stroke="#00d4aa" stroke-width="2"/></g><g transform="translate(150,25)" fill="none" stroke="#1B1464" stroke-width="1.5" opacity=".45"><circle cx="35" cy="35" r="20"/><circle cx="35" cy="35" r="12" stroke-dasharray="3,2"/><circle cx="35" cy="35" r="4" fill="#00d4aa" fill-opacity=".4"/><line x1="50" y1="20" x2="65" y2="10" stroke="#00d4aa"/><circle cx="67" cy="8" r="3" fill="#00d4aa" fill-opacity=".3"/><line x1="20" y1="50" x2="5" y2="60" stroke="#00d4aa"/><circle cx="3" cy="62" r="3" fill="#00d4aa" fill-opacity=".3"/></g><g transform="translate(280,15)" fill="none" stroke="#1B1464" stroke-width="1.5" opacity=".4"><path d="M0 80L15 50 30 65 50 25 70 45 90 10" stroke="#00d4aa" stroke-width="2"/><rect x="0" y="82" width="90" height="2" fill="#1B1464" fill-opacity=".15" rx="1"/></g><text x="420" y="55" font-family="Playfair Display,serif" font-size="14" fill="#1B1464" opacity=".45" font-weight="700">Transformação digital</text><text x="420" y="78" font-family="Montserrat,sans-serif" font-size="10" fill="#666" opacity=".5">Dados, IA e conectividade inteligente</text></svg>
    </div>
    <div class="lead-story" style="margin-top:1rem">
      <h3 class="article-title" style="font-size:1.6rem">Coprel integra dados com Power BI e Fabric da Microsoft</h3>
      <div class="lead-subtitle">Projeto realizado pela White Cube transforma cultura de dados da cooperativa, com acesso para mais de 180 colaboradores</div>
      <div class="byline">Transformação Digital</div>
      <div class="article-body cols-2">
        <p class="drop-cap">A Coprel adotou as soluções Power BI e Fabric da Microsoft, em projeto realizado pela White Cube. A implementação transformou a forma como a cooperativa analisa seus dados operacionais.</p>
        <p>"O cenário anterior limitava a precisão das análises ao exigir bastante tempo para geração de relatórios", explica Giani Carine, coordenadora de Processos e Sistemas da Coprel. Agora, o Power BI é utilizado em todas as áreas e pode ser acessado por mais de 180 colaboradores.</p>
        <p>A cooperativa obtém insights a partir de dados estruturados como faturamento, consumo de energia, informações cadastrais, vendas e tempo de chamadas. Treinamentos do Power BI foram promovidos para fortalecer a cultura de dados.</p>
      </div>
    </div>
    <div class="grid-2">
      <div class="article-card">
        <h3 class="article-title">Projeto LINKA: a transformação digital da Coprel com SAP</h3>
        <div class="byline">Gestão Empresarial</div>
        <div class="article-body">
          <p>A Coprel inicia oficialmente o LINKA, projeto de implementação do ERP SAP S/4HANA. O movimento estratégico marca uma nova fase de operação, buscando maior integração entre áreas e modernização de processos.</p>
          <p>A iniciativa se soma a um cenário em que diversas cooperativas gaúchas estão modernizando seus sistemas de gestão.</p>
        </div>
      </div>
      <div class="article-card">
        <h3 class="article-title">Coprel apresenta solução inovadora em evento de infraestrutura</h3>
        <div class="byline">Eventos do Setor</div>
        <div class="article-body">
          <p>A Coprel marcou presença em um dos principais eventos brasileiros de infraestrutura de internet, apresentando uma solução inovadora desenvolvida pela cooperativa. A participação reforça o posicionamento como referência em tecnologia.</p>
        </div>
      </div>
    </div>
    <div class="info-box">
      <h4>Inovação na prática</h4>
      <p>A Coprel investe constantemente em tecnologia para melhorar seus serviços. Da telemetria nos medidores de energia à fibra óptica no campo, a cooperativa busca soluções que beneficiem diretamente a vida dos cooperados. A leitura do medidor, por exemplo, pode ser feita enviando uma foto pelo WhatsApp (54) 9 3505 1559.</p>
    </div>
    <div class="article-card" style="margin-top:1rem">
      <h3 class="article-title">Transição energética: cooperativas lideram caminho verde</h3>
      <div class="byline">Sustentabilidade</div>
      <div class="article-body cols-2">
        <p>O diretor Mateus Stefanello reforçou o compromisso da Coprel com a transição energética durante a Jornada Nacional de Inovação da Indústria, promovida por Instituto Agregar, Instituto Aliança Empresarial, Sistema FIERGS e CNI.</p>
        <p>A expansão das energias renováveis, a modernização das redes e o crescimento da demanda tornam o setor elétrico cada vez mais estratégico, e as cooperativas estão na vanguarda dessa transformação.</p>
      </div>
    </div>
  </section>

  <!-- CRUZADAS -->
  <section class="page" id="page-cruzadas">
    <h2 class="section-title">Palavras Cruzadas</h2>
    <div class="masthead-rule"></div>
    <p style="font-size:.85rem;color:#666;margin:.6rem 0 1rem;font-family:var(--sans)">Teste seus conhecimentos sobre energia e telecomunicações! Use as setas para navegar e clique em uma dica para ir à palavra.</p>
    <div class="cw-wrap">
      <div id="cw-grid"></div>
      <div class="cw-btns">
        <button onclick="cwVerify()">Verificar</button>
        <button onclick="cwHint()">Dica</button>
        <button onclick="cwReveal()">Revelar</button>
        <button onclick="cwClear()">Limpar</button>
      </div>
      <div class="cw-clues" id="cw-clues"></div>
    </div>
  </section>
</div>
<footer class="newspaper-footer">
  <div class="footer-brand">Jornal Coprel</div>
  Cooperativa de Energia e Desenvolvimento &mdash; Desde 1968<br>
  Ibirubá, RS &mdash; <a href="https://www.coprel.com.br" target="_blank">coprel.com.br</a><br>
  <span style="font-size:.6rem;color:#999;margin-top:.5rem;display:block">&copy; 2026 Coprel Cooperativa. Todos os direitos reservados.</span>
</footer>
<button class="dark-toggle" onclick="toggleDark()" title="Alternar modo escuro">&#127769;</button>
"""

JS = """
document.querySelectorAll('.nav-bar button').forEach(btn=>{
  btn.addEventListener('click',()=>{
    document.querySelectorAll('.nav-bar button').forEach(b=>b.classList.remove('active'));
    document.querySelectorAll('.page').forEach(p=>p.classList.remove('active'));
    btn.classList.add('active');
    document.getElementById('page-'+btn.dataset.page).classList.add('active');
    window.scrollTo({top:0,behavior:'smooth'});
  });
});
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
  g.style.gridTemplateColumns='repeat('+CW.w+',32px)';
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
  ac.forEach(function(i){ch+='<li value="'+i.n+'" onclick="cwFocus('+i.r+','+i.c+',\\'A\\')">'+i.q+'</li>'});
  ch+='</ol><h4>Verticais</h4><ol>';
  dn.forEach(function(i){ch+='<li value="'+i.n+'" onclick="cwFocus('+i.r+','+i.c+',\\'D\\')">'+i.q+'</li>'});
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

# Assemble
html_body = HTML_BODY.replace("{logo}", logo_b64).replace("{edition}", edition_num).replace("{date}", edition_date)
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
{html_body}
<script>{js_final}</script>
</body>
</html>"""

out = HERE / "index.html"
out.write_text(html, encoding="utf-8")
print(f"Built {out.name}: {len(html):,} bytes, {html.count(chr(10))+1} lines")
