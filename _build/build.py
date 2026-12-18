#!/usr/bin/env python3
"""Gera as páginas estáticas do site da LG Business.

Uso: python3 _build/build.py   (a partir da raiz do repositório)
Edite os textos aqui e rode de novo; o HTML gerado vai para a raiz.
"""
import csv
import json
import hashlib
import os
from urllib.parse import quote

RAIZ = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
WHATS = "5514991839154"
FONE = "(14) 99183-9154"
EMAIL = "atendimento@lgbusiness.adm.br"
ENDERECO = "Rua Gérson França, 6-34, Centro, Bauru/SP, CEP 17015-200"
HORARIO = "Segunda a sexta, das 9h às 17h"
MAPA = "https://www.google.com/maps/search/?api=1&query=" + quote("LG Business, Rua Gérson França 6-34, Centro, Bauru SP")
DOMINIO = "https://lgbusiness.adm.br"


def wa(texto):
    return f"https://wa.me/{WHATS}?text={quote(texto)}"


MENU = [
    ("endereco-fiscal-bauru", "Endereço fiscal"),
    ("salas-e-coworking", "Salas"),
    ("bpo-financeiro", "BPO financeiro"),
    ("imoveis", "Imóveis"),
    ("compra-e-venda-de-empresas", "Compra e venda de empresas"),
    ("contato", "Contato"),
]

MARCA_SVG = (
    '<svg width="34" height="22" viewBox="0 0 34 22" aria-hidden="true">'
    '<rect x="1" y="1" width="32" height="20" rx="2" fill="#b08a3e"/>'
    '<rect x="1" y="1" width="32" height="20" rx="2" fill="none" stroke="#082831" stroke-width="1.5"/>'
    '<circle cx="5.5" cy="11" r="1.4" fill="#082831"/><circle cx="28.5" cy="11" r="1.4" fill="#082831"/>'
    '<text x="17" y="15" text-anchor="middle" font-family="Archivo, sans-serif" font-weight="800" font-size="10" fill="#082831">LG</text>'
    "</svg>"
)


# 02/12: cadastro online (formulários da LG em lg-forms) com botão, QR Code e endereço visível.
FORMS = "https://lg-forms.lgdigital-adm.workers.dev/"


def qr_svg(url):
    import io
    import qrcode
    import qrcode.image.svg
    q = qrcode.QRCode(border=0, error_correction=qrcode.constants.ERROR_CORRECT_M)
    q.add_data(url)
    q.make(fit=True)
    b = io.BytesIO()
    q.make_image(image_factory=qrcode.image.svg.SvgPathImage).save(b)
    svg = b.getvalue().decode()
    return svg[svg.index("<svg"):].replace("<svg", '<svg role="img" aria-label="QR Code para ' + url.replace("https://", "") + '"', 1)


def online_html(titulo, texto, chave, origem, botao, passos):
    url = FORMS + chave
    lis = "".join(f"<li>{x}</li>" for x in passos)
    return f"""
<section class="secao escura" id="cadastro-online">
  <div class="conteiner online">
    <div class="online-texto">
      <h2>{titulo}</h2>
      <p>{texto}</p>
      <ol class="online-passos">{lis}</ol>
      <div class="acoes"><a class="botao" href="{url}" target="_blank" rel="noopener" data-origem="{origem}">{botao}</a></div>
    </div>
    <figure class="online-qr">
      <a href="{url}" target="_blank" rel="noopener" data-origem="{origem}-qr" title="Abrir o formulário">{qr_svg(url)}</a>
      <figcaption>Aponte a câmera do celular ou clique no QR Code<br><a href="{url}" target="_blank" rel="noopener" data-origem="{origem}-link">{url.replace("https://", "")}</a></figcaption>
    </figure>
  </div>
</section>
"""



def no_topo(pagina_html, bloco):
    """02/12: cadastro online logo abaixo do título da página, para destacar a contratação."""
    i = pagina_html.index("</section>") + len("</section>")
    return pagina_html[:i] + "\n" + bloco + pagina_html[i:]


def versao(nome):
    with open(os.path.join(RAIZ, nome), "rb") as f:
        return hashlib.md5(f.read()).hexdigest()[:8]


def pagina(caminho, titulo, descricao, corpo, pagina_id, extra_head="", raiz=""):
    caminho = caminho.rstrip("/")
    itens = []
    for href, rotulo in MENU:
        atual = ' aria-current="page"' if caminho == href else ""
        itens.append(f'<a href="{raiz}{href}"{atual}>{rotulo}</a>')
    menu_html = "\n        ".join(itens)
    canonico = DOMINIO + "/" + caminho
    msg_padrao = "Olá! Vim pelo site da LG Business e gostaria de mais informações."
    html = f"""<!doctype html>
<html lang="pt-BR">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
{extra_head}<title>{titulo}</title>
<meta name="description" content="{descricao}">
<link rel="canonical" href="{canonico}">
<meta property="og:title" content="{titulo}">
<meta property="og:description" content="{descricao}">
<meta property="og:type" content="website">
<meta property="og:locale" content="pt_BR">
<link rel="icon" href="{raiz}logo.png" type="image/png">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Plus+Jakarta+Sans:wght@400;500;600;700;800&display=swap" rel="stylesheet">
<link rel="stylesheet" href="{raiz}site.css?v={versao('site.css')}">
</head>
<body data-raiz="{raiz}" data-pagina="{pagina_id}">
<a class="pular" href="#conteudo">Pular para o conteúdo</a>
<header class="topo">
  <div class="conteiner">
    <a class="marca" href="{raiz or './'}"><img src="{raiz}logo.png" alt="LG Business" width="66" height="52"></a>
    <button class="botao-menu" type="button" aria-expanded="false" aria-controls="menu">Menu</button>
    <nav id="menu" class="menu" aria-label="Principal">
        {menu_html}
        <a class="botao whats" href="{wa(msg_padrao)}" target="_blank" rel="noopener" data-origem="menu">WhatsApp</a>
    </nav>
  </div>
</header>
<main id="conteudo">
{corpo}
</main>
<footer class="rodape">
  <div class="conteiner">
    <div class="colunas">
      <div>
        <img class="logo-rodape" src="{raiz}logo.png" alt="LG Business" width="71" height="56" loading="lazy">
        <p>Centro de negócios no Centro de Bauru: endereço fiscal, salas, BPO financeiro, imóveis e compra e venda de empresas.</p>
        <p><a href="{MAPA}" target="_blank" rel="noopener">{ENDERECO}</a></p>
      </div>
      <div>
        <h2>Atendimento</h2>
        <ul>
          <li><a href="{wa(msg_padrao)}" target="_blank" rel="noopener" data-origem="rodape">WhatsApp {FONE}</a></li>
          <li><a href="mailto:{EMAIL}">{EMAIL}</a></li>
          <li>{HORARIO}</li>
        </ul>
      </div>
      <div>
        <h2>Páginas</h2>
        <ul>
          {"".join(f'<li><a href="{raiz}{h}">{r}</a></li>' for h, r in MENU)}
          <li><a href="{raiz}politica-de-privacidade">Política de privacidade</a></li>
        </ul>
      </div>
    </div>
    <div class="legal">
      <p>L.G. Business Ltda., CNPJ 08.468.684/0001-62.<br>Corretor responsável: Nelson de Castro Ramos Neto, CRECI 101.538-F.</p>
    </div>
  </div>
</footer>
<a class="whats-flutuante" href="{wa(msg_padrao)}" target="_blank" rel="noopener" data-origem="flutuante">WhatsApp</a>
<script src="{raiz}site.js?v={versao('site.js')}"></script>
</body>
</html>
"""
    destino = os.path.join(RAIZ, (caminho or "index") + ".html")
    with open(destino, "w", encoding="utf-8") as f:
        f.write(html)


def planos_html(origem):
    return f"""
    <div class="planos">
      <div class="plano">
        <h3>Endereço fiscal</h3>
        <p class="para">Para prestadores de serviço e MEI</p>
        <div class="preco">R$ 149<small>/mês</small></div>
        <ul>
          <li>Domicílio tributário no Centro de Bauru</li>
          <li>Caixa postal individualizada</li>
          <li>Recebimento de correspondências com aviso pelo WhatsApp</li>
        </ul>
        <a class="botao claro" href="{wa('Olá! Quero contratar o plano Endereço fiscal (R$ 149/mês).')}" target="_blank" rel="noopener" data-origem="{origem}-servicos">Contratar este plano</a>
      </div>
      <div class="plano destaque">
        <h3>Endereço fiscal comércio</h3>
        <p class="para">Para empresas com Inscrição Estadual</p>
        <div class="preco">R$ 259<small>/mês</small></div>
        <ul>
          <li>Domicílio tributário no Centro de Bauru</li>
          <li>Caixa postal individualizada</li>
          <li>Recebimento de correspondências com aviso pelo WhatsApp</li>
        </ul>
        <a class="botao claro" href="{wa('Olá! Quero contratar o plano Endereço fiscal comércio (R$ 259/mês).')}" target="_blank" rel="noopener" data-origem="{origem}-comercio">Contratar este plano</a>
      </div>
      <div class="plano">
        <h3>Plano individual</h3>
        <p class="para">Para quem quer trabalhar no local em horário comercial</p>
        <div class="preco">R$ 449<small>/mês</small></div>
        <ul>
          <li>Domicílio tributário no Centro de Bauru</li>
          <li>Caixa postal individualizada</li>
          <li>Recebimento de correspondências com aviso pelo WhatsApp</li>
          <li>Mesa fixa identificada com o nome da empresa</li>
          <li>Wi-Fi e recepção para seus clientes</li>
        </ul>
        <a class="botao claro" href="{wa('Olá! Quero saber do Plano individual (R$ 449/mês).')}" target="_blank" rel="noopener" data-origem="{origem}-mesa">Contratar este plano</a>
      </div>
    </div>
    <p class="nota">Antes de contratar, conferimos se a atividade da sua empresa pode usar o endereço.</p>"""


def montar():
    wa_endereco = wa("Olá! Quero saber sobre o endereço fiscal da LG Business.")

    # ---------- Início ----------
    inicio = f"""
<section class="heroi">
  <div class="conteiner">
    <h1><span class="traco" aria-hidden="true"></span>Sua empresa com endereço no Centro de Bauru.</h1>
    <p class="lead">Endereço fiscal, salas e uma equipe de contadores, corretor e advogados no mesmo lugar, para você cuidar só do seu negócio.</p>
    <div class="acoes">
      <a class="botao whats" href="{wa_endereco}" target="_blank" rel="noopener" data-origem="heroi">Falar no WhatsApp</a>
      <a class="link-seta" href="endereco-fiscal-bauru">Ver planos e preços</a>
    </div>
    <ul class="fatos">
      <li><strong>R$ 149/mês</strong><span>Endereço fiscal com caixa postal individualizada</span></li>
      <li><strong>Centro</strong><span>Rua Gérson França, 6-34, Bauru</span></li>
      <li><strong>CRC, CRECI e OAB</strong><span>Profissionais registrados no mesmo endereço</span></li>
    </ul>
  </div>
</section>

<section class="secao escura">
  <div class="conteiner">
    <h2>Como podemos ajudar</h2>
    <ul class="areas">
      <li><h3>Endereço fiscal e salas</h3><p>Endereço para o CNPJ, salas privativas com vaga de garagem e sala de reunião por hora.</p><a class="ver" href="endereco-fiscal-bauru">Ver planos</a></li>
      <li><h3>BPO financeiro</h3><p>Contas a pagar e a receber, conciliação bancária e relatório mensal da sua empresa.</p><a class="ver" href="bpo-financeiro">Conhecer o serviço</a></li>
      <li><h3>Imóveis</h3><p>Compra, venda e administração de aluguéis em Bauru, com corretor CRECI 101.538-F.</p><a class="ver" href="imoveis">Ver imóveis</a></li>
      <li><h3>Compra e venda de empresas</h3><p>Avaliação e negociação sigilosa para quem quer vender ou comprar um negócio.</p><a class="ver" href="compra-e-venda-de-empresas">Conhecer o serviço</a></li>
    </ul>
  </div>
</section>

<section class="secao marca-faixa">
  <div class="conteiner">
    <h2>Endereço fiscal a partir de R$ 149 por mês</h2>
    <p>Para serviços e comércio, com recepção de correspondências e aviso pelo WhatsApp.</p>
    <div class="acoes">
      <a class="botao" href="endereco-fiscal-bauru">Ver os planos</a>
    </div>
  </div>
</section>
"""
    pagina("", "LG Business | Endereço fiscal, salas e BPO no Centro de Bauru",
           "Endereço fiscal no Centro de Bauru a partir de R$ 149/mês, salas com vaga de garagem, BPO financeiro, imóveis e compra e venda de empresas.",
           inicio, "inicio")

    # ---------- Endereço fiscal ----------
    endereco = f"""
<section class="cabeca-pagina">
  <div class="conteiner">
    <h1>Endereço fiscal no Centro de Bauru</h1>
    <p class="lead">Use o endereço da LG Business como domicílio tributário da sua empresa, com caixa postal individualizada e recebimento de correspondências com aviso pelo WhatsApp. Planos a partir de R$ 149 por mês.</p>
    <div class="acoes">
      <a class="botao whats" href="{wa_endereco}" target="_blank" rel="noopener" data-origem="endereco-topo">Falar no WhatsApp</a>
      <a class="botao claro" href="#cadastro-online" data-origem="endereco-topo-cadastro">Contratar online</a>
    </div>
  </div>
</section>

<section class="secao">
  <div class="conteiner">
    <h2>Planos</h2>
    {planos_html("endereco")}
  </div>
</section>

<section class="secao escura">
  <div class="conteiner">
    <h2>Como funciona</h2>
    <ol class="passos">
      <li><h3>Conte sua atividade</h3><p>Pelo WhatsApp, diga o que sua empresa faz. Conferimos se o endereço atende.</p></li>
      <li><h3>Assine o contrato</h3><p>Enviamos o contrato e os documentos do imóvel pedidos no registro.</p></li>
      <li><h3>Atualize o cadastro</h3><p>Seu contador registra o novo endereço na Junta, na Receita e na Prefeitura.</p></li>
      <li><h3>Receba na recepção</h3><p>Sua empresa ganha uma caixa postal individualizada e avisamos cada correspondência pelo WhatsApp.</p></li>
    </ol>
  </div>
</section>

<section class="secao">
  <div class="conteiner duas">
    <div>
      <h2>O que está incluído</h2>
      <ul class="lista-check">
        <li>Endereço Rua Gérson França, 6-34, Centro, para o cadastro da empresa</li>
        <li>Caixa postal individualizada na recepção</li>
        <li>Recebimento de cartas e encomendas em horário comercial</li>
        <li>Aviso pelo WhatsApp quando chegar correspondência</li>
        <li>Sala de reunião com desconto quando precisar</li>
      </ul>
    </div>
    <div>
      <h2>Peça uma proposta</h2>
      <form class="formulario" data-whats="Olá! Quero contratar o endereço fiscal da LG Business." data-origem="formulario-endereco">
        <label>Seu nome<input name="nome" data-rotulo="Nome" autocomplete="name" required></label>
        <label>O que sua empresa faz<input name="atividade" data-rotulo="Atividade" placeholder="Ex.: consultoria, loja virtual, serviços de TI" required></label>
        <label>Plano de interesse
          <select name="plano" data-rotulo="Plano">
            <option>Endereço fiscal (R$ 149/mês)</option>
            <option>Endereço fiscal comércio (R$ 259/mês)</option>
            <option>Plano individual (R$ 449/mês)</option>
            <option>Ainda não sei</option>
          </select>
        </label>
        <p class="ajuda">O botão abre o WhatsApp com sua mensagem pronta. Nada fica gravado no site.</p>
        <button class="botao whats" type="submit">Enviar pelo WhatsApp</button>
      </form>
    </div>
  </div>
</section>

<section class="secao">
  <div class="conteiner">
    <h2>Perguntas frequentes</h2>
    <div class="faq">
      <details><summary>Posso usar o endereço para abrir ou mudar o CNPJ?</summary><p>Sim. Antes de contratar, conferimos se a atividade da sua empresa pode funcionar com endereço fiscal pelas regras da Prefeitura de Bauru.</p></details>
      <details><summary>Atendem empresas de comércio com Inscrição Estadual?</summary><p>Sim, pelo plano Endereço fiscal comércio, de R$ 259 por mês.</p></details>
      <details><summary>Como recebo minhas correspondências?</summary><p>A recepção recebe em horário comercial ({HORARIO.lower()}) e avisa você pelo WhatsApp. Fica guardada na sua caixa postal individualizada até você retirar.</p></details>
      <details><summary>Posso trabalhar no local?</summary><p>Sim, no Plano individual (R$ 449/mês), com mesa fixa identificada, Wi-Fi e recepção para seus clientes em horário comercial. Para uma sala só sua, veja as <a href="salas-e-coworking">salas privativas</a>.</p></details>
      <details><summary>Quem cuida da mudança de endereço na Junta e na Receita?</summary><p>O seu contador. Se você não tiver um, nossa equipe contábil pode indicar como fazer.</p></details>
    </div>
  </div>
</section>
"""
    faq_ld = {
        "@context": "https://schema.org", "@type": "LocalBusiness", "name": "LG Business",
        "telephone": "+55-14-99183-9154", "email": EMAIL, "url": DOMINIO,
        "address": {"@type": "PostalAddress", "streetAddress": "Rua Gérson França, 6-34", "addressLocality": "Bauru",
                    "addressRegion": "SP", "postalCode": "17015-200", "addressCountry": "BR"},
        "openingHours": "Mo-Fr 09:00-17:00",
    }
    endereco = no_topo(endereco, online_html("Contrate online", "Já escolheu o plano? Faça seu cadastro agora, sem sair de casa. Escolha \"Empresa (endereço fiscal, mesa ou sala)\" no início do formulário.", "lg_cad", "endereco-cadastro", "Fazer meu cadastro", ["Preencha o cadastro pelo celular ou computador (leva poucos minutos).", "Nossa equipe confere os dados e confirma as condições com você.", "O contrato chega por e-mail e WhatsApp para assinar pelo celular."]))
    ld = '<script type="application/ld+json">' + json.dumps(faq_ld, ensure_ascii=False) + "</script>\n"
    pagina("endereco-fiscal-bauru", "Endereço fiscal em Bauru a partir de R$ 149/mês | LG Business",
           "Endereço fiscal e comercial no Centro de Bauru para serviços e comércio, com caixa postal individualizada e recebimento de correspondências.",
           endereco, "endereco-fiscal", ld)

    # ---------- Salas ----------
    salas = f"""
<section class="cabeca-pagina">
  <div class="conteiner">
    <h1>Salas e sala de reunião no Centro de Bauru</h1>
    <p class="lead">Cinco salas privativas com vaga de garagem e uma sala de reunião por hora, no mesmo prédio da recepção.</p>
  </div>
</section>

<section class="secao">
  <div class="conteiner">
    <div class="planos" style="grid-template-columns: repeat(2, minmax(0,1fr));">
      <div class="plano destaque">
        <h3>Sala privativa</h3>
        <p class="para">Para quem precisa de escritório próprio</p>
        <div class="preco">R$ 1.250<small>/mês</small></div>
        <ul>
          <li>Sala só sua, com uma vaga de garagem</li>
          <li>Endereço fiscal da empresa incluído</li>
          <li>Recepção para seus clientes e correspondências</li>
        </ul>
        <a class="botao claro" href="{wa('Olá! Quero saber das salas privativas da LG Business (R$ 1.250/mês).')}" target="_blank" rel="noopener" data-origem="sala-privativa">Agendar visita</a>
      </div>
      <div class="plano">
        <h3>Sala de reunião</h3>
        <p class="para">Para receber clientes ou fazer entrevistas</p>
        <div class="preco">R$ 150<small>/hora</small></div>
        <ul>
          <li>Atendimento com café e bolachas</li>
          <li>Reserva pelo WhatsApp</li>
          <li>Clientes de endereço fiscal pagam R$ 120 a hora</li>
        </ul>
        <a class="botao claro" href="{wa('Olá! Quero reservar a sala de reunião da LG Business.')}" target="_blank" rel="noopener" data-origem="sala-reuniao">Reservar horário</a>
      </div>
    </div>
    <p class="nota">Também temos planos de endereço fiscal com caixa postal individualizada e o Plano individual, com mesa fixa identificada para trabalhar no local. Veja os <a href="endereco-fiscal-bauru">planos de endereço fiscal</a>.</p>
  </div>
</section>

<section class="secao">
  <div class="conteiner duas">
    <div>
      <h2>Coworking em breve</h2>
      <p>Estamos preparando posições compartilhadas para quem quer trabalhar no Centro alguns dias por semana. Entre na lista e avisamos primeiro.</p>
      <div class="acoes"><a class="botao claro" href="{wa('Olá! Quero entrar na lista de espera do coworking da LG Business.')}" target="_blank" rel="noopener" data-origem="coworking">Entrar na lista</a></div>
    </div>
    <div>
      <h2>Visite antes de decidir</h2>
      <p>{ENDERECO}<br>{HORARIO}.</p>
      <p><a href="{MAPA}" target="_blank" rel="noopener">Abrir no Google Maps</a></p>
    </div>
  </div>
</section>
"""
    salas = no_topo(salas, online_html("Alugue sua sala online", "Visitou e gostou da sala? Faça o cadastro da sua empresa por aqui. Escolha \"Empresa (endereço fiscal, mesa ou sala)\" no início do formulário.", "lg_cad", "salas-cadastro", "Fazer meu cadastro", ["Preencha o cadastro pelo celular ou computador (leva poucos minutos).", "Nossa equipe confere os dados e confirma as condições com você.", "O contrato chega por e-mail e WhatsApp para assinar pelo celular."]))
    pagina("salas-e-coworking", "Salas comerciais e sala de reunião no Centro de Bauru | LG Business",
           "Salas privativas com vaga de garagem por R$ 1.250/mês e sala de reunião por R$ 150/hora no Centro de Bauru.",
           salas, "salas")

    # ---------- BPO financeiro ----------
    bpo = f"""
<section class="cabeca-pagina">
  <div class="conteiner">
    <h1>BPO financeiro para pequenas empresas</h1>
    <p class="lead">Nossa equipe cuida da rotina financeira da sua empresa e entrega todo mês os números para você decidir.</p>
    <div class="acoes"><a class="botao whats" href="{wa('Olá! Quero conversar sobre o BPO financeiro da LG Business.')}" target="_blank" rel="noopener" data-origem="bpo-topo">Agendar uma conversa</a></div>
  </div>
</section>

<section class="secao">
  <div class="conteiner duas">
    <div>
      <h2>O que fazemos por você</h2>
      <ul class="lista-check">
        <li>Contas a pagar e a receber</li>
        <li>Conciliação bancária</li>
        <li>Fluxo de caixa atualizado</li>
        <li>Relatório mensal com receitas, despesas e resultado</li>
        <li>Organização dos documentos para o seu contador</li>
      </ul>
    </div>
    <div>
      <h2>Para quem é</h2>
      <p>Para donos de pequenas empresas que perdem horas com boletos e planilhas, ou que não sabem quanto a empresa realmente ganha no mês.</p>
      <p>Clientes de endereço fiscal da LG Business já estão no mesmo prédio da equipe que faz o serviço.</p>
    </div>
  </div>
</section>

<section class="secao escura">
  <div class="conteiner">
    <h2>Como começamos</h2>
    <ol class="passos">
      <li><h3>Conversa inicial</h3><p>Entendemos como o financeiro da empresa funciona hoje.</p></li>
      <li><h3>Proposta</h3><p>Você recebe o escopo e o valor mensal por escrito.</p></li>
      <li><h3>Organização</h3><p>Montamos as rotinas e acessos com você.</p></li>
      <li><h3>Rotina mensal</h3><p>Cuidamos do dia a dia e enviamos o relatório todo mês.</p></li>
    </ol>
  </div>
</section>
"""
    pagina("bpo-financeiro", "BPO financeiro em Bauru | LG Business",
           "Terceirize o financeiro da sua empresa: contas a pagar e a receber, conciliação bancária, fluxo de caixa e relatórios mensais em Bauru.",
           bpo, "bpo")

    # ---------- Imóveis ----------
    # Banco de imóveis: todos ficam guardados em imoveis.json; só os com "publicado": true vão para o site.
    with open(os.path.join(RAIZ, "_build", "imoveis.json"), encoding="utf-8") as f:
        todos = json.load(f)
    imoveis = [i for i in todos if i.get("publicado", True)]
    import glob
    ativas = {i["pagina"] + ".html" for i in imoveis}
    for arq in glob.glob(os.path.join(RAIZ, "imovel-*.html")):
        if os.path.basename(arq) not in ativas:
            os.remove(arq)
    lista_js = [{k: v for k, v in i.items() if k not in ("descricao", "publicado", "arquivado_motivo")} for i in imoveis]
    dados = "<script>window.IMOVEIS = " + json.dumps(lista_js, ensure_ascii=False) + ";</script>\n"
    tipos = sorted({i["tipo"] for i in imoveis})
    botoes_tipo = "".join(
        f'<button type="button" data-grupo="tipo" data-valor="{t}" aria-pressed="false">{t}</button>' for t in tipos)
    imv = f"""
<section class="cabeca-pagina">
  <div class="conteiner">
    <h1>Imóveis em Bauru</h1>
    <p class="lead">Casas, apartamentos, salões e terrenos para comprar ou alugar, com corretor responsável Nelson de Castro Ramos Neto, CRECI 101.538-F.</p>
  </div>
</section>

<section class="secao" style="padding-top:0">
  <div class="conteiner">
    <div class="filtros" role="group" aria-label="Finalidade">
      <button type="button" data-grupo="finalidade" data-valor="todos" aria-pressed="true">Todos</button>
      <button type="button" data-grupo="finalidade" data-valor="venda" aria-pressed="false">Comprar</button>
      <button type="button" data-grupo="finalidade" data-valor="locacao" aria-pressed="false">Alugar</button>
    </div>
    <div class="filtros" role="group" aria-label="Tipo de imóvel">
      <button type="button" data-grupo="tipo" data-valor="todos" aria-pressed="true">Todos os tipos</button>
      {botoes_tipo}
    </div>
    <p class="contagem" id="contagem-imoveis" aria-live="polite"></p>
    <ul class="imoveis" id="lista-imoveis"></ul>
    <p class="nota">Valores sujeitos a alteração sem aviso. Endereço exato e visitas pelo WhatsApp.</p>
  </div>
</section>

<section class="secao escura">
  <div class="conteiner duas">
    <div>
      <h2>Administração de aluguéis</h2>
      <p>Para proprietários que querem renda sem dor de cabeça: anunciamos, escolhemos o inquilino, cuidamos do contrato, da cobrança e das vistorias.</p>
      <div class="acoes"><a class="botao whats" href="{wa('Olá! Tenho um imóvel e quero saber da administração de aluguel da LG Business.')}" target="_blank" rel="noopener" data-origem="administracao">Falar sobre meu imóvel</a></div>
    </div>
    <div>
      <h2>Quer vender seu imóvel?</h2>
      <p>Avaliamos o preço de mercado e cuidamos da divulgação e da negociação até a escritura.</p>
      <div class="acoes"><a class="botao claro" href="{wa('Olá! Quero vender meu imóvel com a LG Business.')}" target="_blank" rel="noopener" data-origem="vender-imovel">Avaliar meu imóvel</a></div>
    </div>
  </div>
</section>
"""
    imv = no_topo(imv, online_html("Cadastro para locação", "Vai alugar um imóvel com a LG, é fiador ou proprietário? Faça seu cadastro online. No início do formulário, escolha se você é inquilino, fiador ou proprietário.", "lg_cad", "imoveis-cadastro", "Fazer meu cadastro", ["Preencha o cadastro pelo celular ou computador.", "Envie o comprovante de renda pelo WhatsApp ou e-mail, quando pedido.", "O contrato chega por e-mail e WhatsApp para assinar pelo celular, depois da vistoria."]))
    pagina("imoveis", "Imóveis à venda e para alugar em Bauru | LG Business",
           "Casas, apartamentos, salões e terrenos à venda e para alugar em Bauru. Administração de aluguéis com corretor CRECI 101.538-F.",
           imv, "imoveis", dados)

    # ---------- Página de cada imóvel ----------
    def moeda(v):
        return "R$ " + f"{v:,.0f}".replace(",", ".")
    for im in imoveis:
        bairro = im["bairro"] or "Bauru"
        ficha = []
        if im["dormitorios"]: ficha.append(f'{im["dormitorios"]} {"dormitório" if im["dormitorios"] == 1 else "dormitórios"}')
        if im["suites"]: ficha.append(f'{im["suites"]} {"suíte" if im["suites"] == 1 else "suítes"}')
        if im["garagens"]: ficha.append(f'{im["garagens"]} {"vaga" if im["garagens"] == 1 else "vagas"}')
        precos = []
        if im["venda"]: precos.append(f'<div class="preco">{moeda(im["venda"])}<small> venda</small></div>')
        if im["locacao"]: precos.append(f'<div class="preco">{moeda(im["locacao"])}<small>/mês aluguel</small></div>')
        if not precos: precos.append('<div class="preco"><small>Valor sob consulta</small></div>')
        fotos = ""
        if im["fotos"]:
            itens = "".join(
                f'<a href="fotos-imoveis/{im["ref"]}/{n}.jpg" target="_blank" rel="noopener"><img src="fotos-imoveis/{im["ref"]}/{n}{"" if n == 1 else "-p"}.jpg" alt="{im["tipo"]} em {bairro}, foto {n}" loading="{"eager" if n == 1 else "lazy"}"></a>'
                for n in range(1, im["fotos"] + 1))
            fotos = f'<div class="galeria">{itens}</div>'
        else:
            fotos = '<p class="nota">Fotos deste imóvel sob pedido pelo WhatsApp.</p>'
        msg = f'Olá! Tenho interesse no imóvel Ref. {im["ref"]}: {im["tipo"]} em {bairro} ({im["finalidade"].lower()}). Pode me passar mais detalhes e agendar uma visita?'
        corpo = f"""
<section class="cabeca-pagina">
  <div class="conteiner">
    <p class="nota" style="margin:0 0 .75rem"><a href="imoveis">Voltar para os imóveis</a></p>
    <h1>{im["tipo"]} em {bairro}</h1>
    <p class="lead">{im["finalidade"]}, Ref. {im["ref"]}.{" " + ", ".join(ficha).capitalize() + "." if ficha else ""}</p>
  </div>
</section>
<section class="secao" style="padding-top:1.5rem">
  <div class="conteiner">
    {fotos}
    <div class="duas" style="margin-top:2.5rem">
      <div>
        <h2>Sobre o imóvel</h2>
        <p>{im["descricao"] or "Peça a descrição completa pelo WhatsApp."}</p>
      </div>
      <div class="caixa-preco">
        {"".join(precos)}
        <div class="acoes"><a class="botao whats" href="{wa(msg)}" target="_blank" rel="noopener" data-origem="imovel-{im["ref"]}">Agendar visita pelo WhatsApp</a></div>
        <p class="nota">Corretor responsável: Nelson de Castro Ramos Neto, CRECI 101.538-F. Valores sujeitos a alteração.</p>
      </div>
    </div>
  </div>
</section>
"""
        resumo = f'{im["tipo"]} para {im["finalidade"].lower()} em {bairro}, Bauru/SP. ' + (", ".join(ficha) + "." if ficha else "")
        pagina(im["pagina"], f'{im["tipo"]} em {bairro}, Bauru — Ref. {im["ref"]} | LG Business', resumo, corpo, "imovel")

    # ---------- M&A ----------
    # Anúncios cegos: nada que identifique a empresa. Detalhes só após termo de sigilo.
    # Formulário público de interesse: gera o termo de sigilo e manda ao ZapSign (Apps Script, aoInteresseEmpresa).
    FORM_INTERESSE = "https://docs.google.com/forms/d/e/1FAIpQLSdXl8VFS6aB5bG8on7YoNTFRsZUNrxUSlbVqCmc4uUwDzu9dQ/viewform?usp=pp_url&entry.802274345="
    OPORTUNIDADES = [
        {"cod": "EMP-01", "form": "EMP-01 – Indústria de máquinas", "tipo": "Venda", "setor": "Indústria de máquinas", "regiao": "Interior de São Paulo",
         "fatos": [("Tempo de mercado", "mais de 50 anos"), ("Faturamento", "média de R$ 100 mil por mês"),
                   ("Lucro líquido", "margem em torno de 10%"), ("Funcionários", "até 5"),
                   ("Imóvel", "próprio, fora da negociação"), ("Preço", "sob consulta")],
         "destaques": ["Equipe treinada", "Patentes de fabricação", "Opera sem o dono no dia a dia"],
         "motivo": "Mudança de foco dos sócios"},
        {"cod": "EMP-02", "form": "EMP-02 – Lavanderia industrial", "tipo": "Venda", "setor": "Lavanderia industrial", "regiao": "Bauru/SP",
         "fatos": [("Tempo de mercado", "mais de 20 anos"), ("Faturamento", "média de R$ 120 mil por mês"),
                   ("Lucro líquido", "margem em torno de 12%"), ("Funcionários", "entre 10 e 20"),
                   ("Imóvel", "alugado, com imóvel adicional incluído na negociação"), ("Preço", "sob consulta")],
         "destaques": ["Equipe treinada", "Maquinário próprio e sem dívidas", "Opera sem o dono no dia a dia"],
         "motivo": "Mudança de foco dos sócios"},
        {"cod": "EMP-03", "form": "EMP-03 – Aplicativo de entrega e gestão para o comércio (investidor ou sócio)", "tipo": "Investidor ou sócio", "setor": "Aplicativo de entrega e gestão para o comércio",
         "regiao": "Bauru/SP e interior de São Paulo",
         "fatos": [("Tempo de mercado", "mais de 20 anos; com o aplicativo, mais de 5 anos"),
                   ("Faturamento", "média de R$ 40 mil por mês"),
                   ("Lucro líquido", "margem em torno de 15%"), ("Funcionários", "até 5"),
                   ("Imóvel", "alugado, fora da negociação"), ("Condições", "sob consulta")],
         "destaques": ["Equipe treinada", "Marca registrada e algoritmo próprio",
                       "Procura investidor ou sócio que atue no ramo"],
         "motivo": "Consolidar a marca e ampliar a área de atuação"},
    ]
    cards = ""
    for o in OPORTUNIDADES:
        fatos = "".join(f"<div><dt>{k}</dt><dd>{v}</dd></div>" for k, v in o["fatos"])
        dest = "".join(f"<li>{d}</li>" for d in o["destaques"])
        msg = f"Olá! Tenho interesse na Oportunidade {o['cod']} ({o['setor']}). Aceito assinar o termo de sigilo para receber os detalhes."
        form = FORM_INTERESSE + quote(o["form"])
        cards += f"""
      <li class="oport" id="{o['cod'].lower()}">
        <p class="oport-tipo">{o['tipo']} · {o['regiao']}</p>
        <h3>Oportunidade {o['cod']}</h3>
        <p class="oport-setor">{o['setor']}</p>
        <dl>{fatos}</dl>
        <ul class="oport-dest">{dest}</ul>
        <p class="oport-motivo">Motivo: {o['motivo']}</p>
        <a class="botao" href="{form}" target="_blank" rel="noopener" data-origem="ma-{o['cod'].lower()}">Tenho interesse</a>
        <a class="oport-whats" href="{wa(msg)}" target="_blank" rel="noopener" data-origem="ma-{o['cod'].lower()}-whats">Prefiro falar pelo WhatsApp</a>
      </li>"""
    ma = f"""
<section class="cabeca-pagina">
  <div class="conteiner">
    <h1>Compra e venda de empresas</h1>
    <p class="lead">Assessoria para vender ou comprar um negócio com segurança: do valor da empresa à assinatura do contrato, com sigilo em todas as etapas.</p>
    <div class="acoes"><a class="botao whats" href="{wa('Olá! Quero uma conversa sigilosa sobre compra ou venda de empresa.')}" target="_blank" rel="noopener" data-origem="ma-topo">Marcar conversa sigilosa</a> <a class="botao claro" href="#cadastro-online" data-origem="ma-topo-interesse">Registrar interesse online</a></div>
  </div>
</section>

<section class="secao" id="oportunidades">
  <div class="conteiner">
    <h2>Oportunidades abertas</h2>
    <p class="nota">Para preservar as empresas, os anúncios não trazem nome, endereço nem números exatos. Para receber os detalhes, clique em "Tenho interesse": o termo de sigilo chega no seu e-mail para assinar pelo celular.</p>
    <ul class="oportunidades">{cards}
    </ul>
  </div>
</section>

<section class="secao">
  <div class="conteiner">
    <h2>Como conduzimos uma venda</h2>
    <ol class="passos">
      <li><h3>Avaliação</h3><p>Estimamos quanto vale a empresa a partir dos números e do mercado.</p></li>
      <li><h3>Preparação</h3><p>Organizamos documentos e corrigimos o que pode afastar compradores.</p></li>
      <li><h3>Busca e negociação</h3><p>Apresentamos a empresa só a interessados que assinam termo de sigilo.</p></li>
      <li><h3>Contrato</h3><p>Advogados parceiros acompanham a análise e o contrato até a assinatura.</p></li>
    </ol>
  </div>
</section>

<section class="secao escura">
  <div class="conteiner duas">
    <div>
      <h2>Para quem está comprando</h2>
      <p>Ajudamos a encontrar negócios à venda, a conferir os números e a negociar preço e condições.</p>
    </div>
    <div>
      <h2>Depois da negociação</h2>
      <p>O novo dono pode contar com nosso BPO financeiro e com o endereço fiscal no Centro na transição.</p>
    </div>
  </div>
</section>
"""
    ma = no_topo(ma, online_html("Tenho interesse em uma oportunidade", "Escolha a oportunidade e deixe seus dados. Você recebe o termo de sigilo para assinar pelo celular e, depois, os detalhes da empresa.", "lg_int", "ma-cadastro", "Registrar meu interesse", ["Preencha o formulário de interesse.", "Assine o termo de sigilo que chega por e-mail e WhatsApp.", "Receba os detalhes da oportunidade e marque uma conversa."]))
    pagina("compra-e-venda-de-empresas", "Compra e venda de empresas em Bauru | LG Business",
           "Assessoria sigilosa para comprar ou vender empresas em Bauru e região: avaliação, preparação, negociação e contrato.",
           ma, "ma")

    # ---------- Contato ----------
    contato = f"""
<section class="cabeca-pagina">
  <div class="conteiner">
    <h1>Fale com a LG Business</h1>
    <p class="lead">Atendemos pelo WhatsApp, por e-mail ou pessoalmente no Centro de Bauru.</p>
  </div>
</section>
<section class="secao" style="padding-top:0">
  <div class="conteiner duas">
    <div>
      <ul class="lista-check">
        <li><a href="{wa('Olá! Vim pelo site da LG Business.')}" target="_blank" rel="noopener" data-origem="contato">WhatsApp {FONE}</a></li>
        <li><a href="mailto:{EMAIL}">{EMAIL}</a></li>
        <li><a href="{MAPA}" target="_blank" rel="noopener">{ENDERECO}</a></li>
        <li>{HORARIO}</li>
      </ul>
    </div>
    <div>
      <form class="formulario" data-whats="Olá! Vim pelo site da LG Business." data-origem="formulario-contato">
        <label>Seu nome<input name="nome" data-rotulo="Nome" autocomplete="name" required></label>
        <label>Assunto
          <select name="assunto" data-rotulo="Assunto">
            <option>Endereço fiscal</option>
            <option>Salas e sala de reunião</option>
            <option>BPO financeiro</option>
            <option>Imóveis</option>
            <option>Compra e venda de empresas</option>
            <option>Outro assunto</option>
          </select>
        </label>
        <label>Mensagem<textarea name="mensagem" data-rotulo="Mensagem"></textarea></label>
        <p class="ajuda">O botão abre o WhatsApp com sua mensagem pronta. Nada fica gravado no site.</p>
        <button class="botao whats" type="submit">Enviar pelo WhatsApp</button>
      </form>
    </div>
  </div>
</section>
"""
    pagina("contato", "Contato | LG Business Bauru",
           "WhatsApp (14) 99183-9154, atendimento@lgbusiness.adm.br e endereço na Rua Gérson França, 6-34, Centro, Bauru.",
           contato, "contato")

    # ---------- Privacidade ----------
    priv = f"""
<section class="cabeca-pagina">
  <div class="conteiner">
    <h1>Política de privacidade</h1>
    <p>Esta página explica como a L.G. Business Ltda. (CNPJ 08.468.684/0001-62) trata dados pessoais neste site, conforme a Lei Geral de Proteção de Dados (Lei 13.709/2018).</p>
    <h2>Dados que recebemos</h2>
    <p>O site não grava os dados digitados nos formulários. Ao clicar em enviar, o WhatsApp abre com a sua mensagem, e só a recebemos se você decidir enviá-la. Usamos o que você nos enviar apenas para responder e prestar o serviço pedido.</p>
    <p>Os cadastros online (contratação, locação e interesse em oportunidades) são enviados à LG Business e usados só para analisar o pedido, preparar o contrato e falar com você. Ficam guardados enquanto houver relação comercial ou obrigação legal.</p>
    <h2>Cookies e medição</h2>
    <p>Se você aceitar no aviso de cookies, usamos ferramentas do Google e da Meta para medir visitas e saber quais anúncios trazem contatos. Se recusar, essas ferramentas não são carregadas. Você pode mudar a escolha limpando os dados do site no seu navegador.</p>
    <h2>Seus direitos</h2>
    <p>Você pode pedir acesso, correção ou exclusão dos seus dados pelo e-mail <a href="mailto:{EMAIL}">{EMAIL}</a>.</p>
  </div>
</section>
"""
    pagina("politica-de-privacidade", "Política de privacidade | LG Business",
           "Como a LG Business trata dados pessoais neste site.", priv, "privacidade")

    # ---------- 404 ----------
    p404 = f"""
<section class="cabeca-pagina">
  <div class="conteiner">
    <h1>Esta página mudou de endereço</h1>
    <p class="lead">O site da LG Business foi renovado. Escolha uma área no menu ou fale com a gente pelo WhatsApp.</p>
    <div class="acoes"><a class="botao" href="./">Ir para o início</a></div>
  </div>
</section>
"""
    base404 = ("<script>(function(){var b=location.pathname.indexOf('/lgbusiness-site/')===0?'/lgbusiness-site/':'/';"
               "document.write('<base href=\\''+b+'\\'>');"
               "var m={'site/conteudo/bpo':'bpo-financeiro','site/conteudo/m-a':'compra-e-venda-de-empresas',"
               "'site/conteudo/parceiros-profissionais':'','estrutura-organizacional':'','site/imoveis':'imoveis',"
               "'site/contato':'contato','site':''};"
               "var p=location.pathname.slice(b.length).replace(/\\/$/,'');"
               "if(Object.prototype.hasOwnProperty.call(m,p)){location.replace(b+m[p]);}"
               "else if(/^site\\//.test(p)){location.replace(b);}})();</script>\n")
    pagina("404", "Página não encontrada | LG Business", "Página não encontrada.", p404, "404", base404)

    # ---------- endereços do site antigo que o Google ainda mostra (12/12/2026) ----------
    # Página real (200) com redirecionamento imediato e canonical para a página nova,
    # para o Google trocar os resultados antigos (telefone (14) 99130-3017 etc.) pelos novos.
    def redirecionar(caminho, destino):
        url = "https://lgbusiness.adm.br/" + destino
        os.makedirs(os.path.join(RAIZ, caminho), exist_ok=True)
        with open(os.path.join(RAIZ, caminho, "index.html"), "w", encoding="utf-8") as f:
            f.write('<!doctype html><html lang="pt-BR"><head><meta charset="utf-8">'
                    '<title>LG Business</title><meta name="robots" content="noindex">'
                    '<link rel="canonical" href="%s"><meta http-equiv="refresh" content="0; url=%s">'
                    '<script>location.replace("%s")</script></head><body>'
                    '<p>Esta página mudou: <a href="%s">%s</a>. WhatsApp (14) 99183-9154.</p></body></html>\n'
                    % (url, url, url, url, url))
    redirecionar("site/contato", "contato")
    redirecionar("estrutura-organizacional", "")
    redirecionar("site/conteudo/parceiros-profissionais", "")

    # ---------- robots e sitemap ----------
    with open(os.path.join(RAIZ, "robots.txt"), "w") as f:
        f.write(f"User-agent: *\nAllow: /\nSitemap: {DOMINIO}/sitemap.xml\n")
    urls = ["", "endereco-fiscal-bauru", "salas-e-coworking", "bpo-financeiro", "imoveis",
            "compra-e-venda-de-empresas", "contato", "politica-de-privacidade"]
    with open(os.path.join(RAIZ, "_build", "imoveis.json"), encoding="utf-8") as f:
        urls += [i["pagina"] for i in json.load(f) if i.get("publicado", True)]
    with open(os.path.join(RAIZ, "sitemap.xml"), "w") as f:
        f.write('<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n')
        for u in urls:
            f.write(f"  <url><loc>{DOMINIO}/{u}</loc></url>\n")
        f.write("</urlset>\n")


if __name__ == "__main__":
    montar()
    print("Site gerado.")
