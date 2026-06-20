from pathlib import Path

import streamlit as st


st.set_page_config(
    page_title="Radar Agi | Risco Preventivo",
    page_icon="📡",
    layout="wide",
    initial_sidebar_state="expanded",
)


def carregar_dados():
    """Base 100% fictícia para demonstração visual do Radar Agi."""
    return [
        {"nome": "Ana Souza", "idade": 67, "tipo": "INSS", "renda": 3200, "saldo_devedor": 4100,
         "comprometimento": 22, "score_bureau": 805, "divida_vencida": "Não", "consultas": 1,
         "historico_atraso": "Não", "uso_limite": 18, "queda_movimentacao": 4,
         "pressao_economica": "Baixa", "relacionamento_meses": 58, "produto": "Consignado INSS"},
        {"nome": "Bruno Almeida", "idade": 38, "tipo": "CLT", "renda": 5800, "saldo_devedor": 12500,
         "comprometimento": 39, "score_bureau": 660, "divida_vencida": "Não", "consultas": 3,
         "historico_atraso": "Não", "uso_limite": 54, "queda_movimentacao": 17,
         "pressao_economica": "Média", "relacionamento_meses": 18, "produto": "Cartão"},
        {"nome": "Carla Mendes", "idade": 45, "tipo": "Servidor público", "renda": 8900, "saldo_devedor": 28600,
         "comprometimento": 58, "score_bureau": 520, "divida_vencida": "Não", "consultas": 5,
         "historico_atraso": "Sim", "uso_limite": 74, "queda_movimentacao": 29,
         "pressao_economica": "Média", "relacionamento_meses": 23, "produto": "Consignado público"},
        {"nome": "Diego Santos", "idade": 31, "tipo": "CLT", "renda": 4100, "saldo_devedor": 19700,
         "comprometimento": 82, "score_bureau": 385, "divida_vencida": "Sim", "consultas": 9,
         "historico_atraso": "Sim", "uso_limite": 94, "queda_movimentacao": 48,
         "pressao_economica": "Alta", "relacionamento_meses": 8, "produto": "Crédito pessoal"},
        {"nome": "Elisa Rocha", "idade": 59, "tipo": "INSS", "renda": 2750, "saldo_devedor": 3300,
         "comprometimento": 24, "score_bureau": 760, "divida_vencida": "Não", "consultas": 1,
         "historico_atraso": "Não", "uso_limite": 31, "queda_movimentacao": 7,
         "pressao_economica": "Baixa", "relacionamento_meses": 72, "produto": "Consignado INSS"},
        {"nome": "Felipe Nunes", "idade": 42, "tipo": "Servidor público", "renda": 7600, "saldo_devedor": 31800,
         "comprometimento": 68, "score_bureau": 470, "divida_vencida": "Sim", "consultas": 6,
         "historico_atraso": "Não", "uso_limite": 86, "queda_movimentacao": 35,
         "pressao_economica": "Alta", "relacionamento_meses": 41, "produto": "Crédito pessoal"},
        {"nome": "Gabriela Lima", "idade": 28, "tipo": "CLT", "renda": 4600, "saldo_devedor": 8900,
         "comprometimento": 34, "score_bureau": 710, "divida_vencida": "Não", "consultas": 2,
         "historico_atraso": "Não", "uso_limite": 47, "queda_movimentacao": 14,
         "pressao_economica": "Baixa", "relacionamento_meses": 14, "produto": "FGTS"},
        {"nome": "Hugo Ferreira", "idade": 52, "tipo": "Servidor público", "renda": 10400, "saldo_devedor": 22400,
         "comprometimento": 46, "score_bureau": 610, "divida_vencida": "Não", "consultas": 4,
         "historico_atraso": "Não", "uso_limite": 67, "queda_movimentacao": 21,
         "pressao_economica": "Média", "relacionamento_meses": 55, "produto": "Consignado público"},
    ]


def classificar_risco(score):
    if score <= 25:
        return "Verde", "Risco baixo", "#22A668"
    if score <= 50:
        return "Amarelo", "Atenção preventiva", "#E6B323"
    if score <= 75:
        return "Laranja", "Risco médio", "#F47C2C"
    return "Vermelho", "Alto risco", "#D94343"


def calcular_risco(cliente):
    """Modelo explicável e demonstrativo: não é motor de crédito real."""
    pontos = 0
    fatores = []

    comprometimento = cliente["comprometimento"]
    if comprometimento > 60:
        pontos += 24
        fatores.append(f"Comprometimento de renda alto ({comprometimento}%)")
    elif comprometimento > 40:
        pontos += 16
        fatores.append(f"Comprometimento de renda elevado ({comprometimento}%)")
    elif comprometimento > 25:
        pontos += 8
        fatores.append(f"Comprometimento de renda em atenção ({comprometimento}%)")

    score_bureau = cliente["score_bureau"]
    if score_bureau < 500:
        pontos += 24
        fatores.append(f"Score de bureau abaixo de 500 ({score_bureau})")
    elif score_bureau < 700:
        pontos += 12
        fatores.append(f"Score de bureau em faixa intermediária ({score_bureau})")

    if cliente["divida_vencida"] == "Sim":
        pontos += 18
        fatores.append("Dívida vencida registrada no bureau")

    consultas = cliente["consultas"]
    if consultas >= 8:
        pontos += 10
        fatores.append(f"Muitas consultas recentes ao CPF ({consultas})")
    elif consultas >= 5:
        pontos += 6
        fatores.append(f"Volume relevante de consultas recentes ({consultas})")
    elif consultas >= 3:
        pontos += 3

    if cliente["historico_atraso"] == "Sim":
        pontos += 18
        fatores.append("Histórico de atraso no Agibank")

    uso_limite = cliente["uso_limite"]
    if uso_limite > 80:
        pontos += 12
        fatores.append(f"Uso do limite acima de 80% ({uso_limite}%)")
    elif uso_limite > 60:
        pontos += 6
        fatores.append(f"Uso do limite elevado ({uso_limite}%)")

    queda = cliente["queda_movimentacao"]
    if queda > 30:
        pontos += 10
        fatores.append(f"Queda de movimentação acima de 30% ({queda}%)")
    elif queda > 15:
        pontos += 5
        fatores.append(f"Queda de movimentação percebida ({queda}%)")

    pressao = cliente["pressao_economica"]
    if pressao == "Alta":
        pontos += 10
        fatores.append("Localidade com pressão econômica alta")
    elif pressao == "Média":
        pontos += 5
        fatores.append("Localidade com pressão econômica média")

    if cliente["relacionamento_meses"] >= 36 and cliente["historico_atraso"] == "Não":
        pontos -= 4
    if not fatores:
        fatores.append("Sinais financeiros e comportamentais dentro de faixas estáveis")

    score = max(0, min(round(pontos), 100))
    classificacao, descricao, cor = classificar_risco(score)
    return score, classificacao, descricao, cor, fatores


def fatores_prioritarios(cliente):
    """Expõe os impactos mais relevantes para leitura rápida do analista."""
    impactos = []
    if cliente["comprometimento"] > 60:
        impactos.append((24, "Comprometimento de renda muito alto"))
    elif cliente["comprometimento"] > 40:
        impactos.append((16, "Comprometimento de renda elevado"))
    elif cliente["comprometimento"] > 25:
        impactos.append((8, "Comprometimento de renda em atenção"))

    if cliente["score_bureau"] < 500:
        impactos.append((24, "Score de bureau abaixo de 500"))
    elif cliente["score_bureau"] < 700:
        impactos.append((12, "Score de bureau em faixa intermediária"))
    if cliente["divida_vencida"] == "Sim":
        impactos.append((18, "Dívida vencida registrada em bureau"))
    if cliente["historico_atraso"] == "Sim":
        impactos.append((18, "Histórico de atraso no Agibank"))
    if cliente["uso_limite"] > 80:
        impactos.append((12, "Uso do limite acima de 80%"))
    elif cliente["uso_limite"] > 60:
        impactos.append((6, "Uso do limite elevado"))
    if cliente["queda_movimentacao"] > 30:
        impactos.append((10, "Queda de movimentação acima de 30%"))
    elif cliente["queda_movimentacao"] > 15:
        impactos.append((5, "Queda de movimentação percebida"))
    if cliente["consultas"] >= 8:
        impactos.append((10, "Muitas consultas recentes ao CPF"))
    elif cliente["consultas"] >= 5:
        impactos.append((6, "Consultas recentes em volume relevante"))
    if cliente["pressao_economica"] == "Alta":
        impactos.append((10, "Pressão econômica regional alta"))
    elif cliente["pressao_economica"] == "Média":
        impactos.append((5, "Pressão econômica regional média"))

    return sorted(impactos, key=lambda item: item[0], reverse=True)


def recomendar_acao(classificacao):
    acoes = {
        "Verde": [
            "Manter relacionamento saudável.",
            "Oferecer produtos seguros e de baixo risco.",
            "Sugerir reserva financeira ou investimento conservador.",
        ],
        "Amarelo": [
            "Enviar educação financeira personalizada.",
            "Alertar sobre orçamento e comprometimento de renda.",
            "Sugerir organização de vencimentos.",
        ],
        "Laranja": [
            "Oferecer renegociação preventiva.",
            "Ajustar data de vencimento.",
            "Reduzir temporariamente novas ofertas de crédito.",
            "Realizar contato humanizado por WhatsApp, app ou hub.",
        ],
        "Vermelho": [
            "Pausar novas concessões de crédito.",
            "Oferecer condição especial de regularização.",
            "Simular parcelamento da dívida.",
            "Oferecer desconto para pagamento antecipado ou amortização.",
            "Evitar negativação e cobrança mais pesada.",
        ],
    }
    return acoes[classificacao]


def moeda(valor):
    return f"R$ {valor:,.2f}".replace(",", "X").replace(".", ",").replace("X", ".")


def renderizar_semaforo(classificacao, score, chave="principal"):
    luzes = [
        ("Verde", "#22A668"),
        ("Amarelo", "#E6B323"),
        ("Laranja", "#F47C2C"),
        ("Vermelho", "#D94343"),
    ]
    html_luzes = ""
    for nome, cor in luzes:
        ativa = "ativo" if nome == classificacao else ""
        html_luzes += (
            f"<div class='luz-wrap'><div class='luz {ativa}' style='background:{cor};'></div>"
            f"<span>{nome}</span></div>"
        )
    _, descricao, cor_ativa = classificar_risco(score)
    st.markdown(
        f"""
        <div class='semaforo-card' id='semaforo-{chave}'>
            <div class='eyebrow'>SEMÁFORO DE RISCO</div>
            <div class='luzes'>{html_luzes}</div>
            <div class='risco-atual' style='color:{cor_ativa};'>{classificacao}</div>
            <div class='risco-descricao'>{descricao} · Score {score}/100</div>
        </div>
        """,
        unsafe_allow_html=True,
    )


def renderizar_evolucao_risco(score):
    """Mini histórico ilustrativo para explicar tendência; dados fictícios."""
    m3 = max(0, min(100, score - 12))
    m2 = max(0, min(100, score - 6))
    valores = [("Há 3 meses", m3), ("Há 2 meses", m2), ("Atual", score)]
    barras = "".join(
        f"<div class='trend-item'><div class='trend-value'>{valor}</div>"
        f"<div class='trend-bar' style='height:{max(16, valor)}px;'></div>"
        f"<span>{rotulo}</span></div>" for rotulo, valor in valores
    )
    st.markdown(
        f"<div class='trend-card'><div class='eyebrow'>EVOLUÇÃO SIMULADA DO RISCO</div>"
        f"<div class='trend-bars'>{barras}</div><div class='trend-note'>Indicadores fictícios dos últimos 3 meses</div></div>",
        unsafe_allow_html=True,
    )


def simular_condicao_especial(cliente):
    st.markdown("### Simulador de condição especial")
    st.caption("Monte uma proposta demonstrativa de regularização e avalie seu impacto preventivo.")
    col1, col2 = st.columns(2)
    with col1:
        desconto_pct = st.slider("Desconto preventivo", 0, 15, 8, format="%d%%", key="desconto")
    with col2:
        parcelas = st.slider("Número de parcelas", 1, 24, 12, key="parcelas")

    saldo = cliente["saldo_devedor"]
    desconto = saldo * desconto_pct / 100
    valor_final = saldo - desconto
    parcela = valor_final / parcelas
    chance_atual = max(22, min(45, round(29 + cliente["score_bureau"] / 45 - cliente["comprometimento"] / 4)))
    chance_proposta = min(86, round(chance_atual + desconto_pct * 2 + min(parcelas, 12) * 0.9))
    custo_evitavel = saldo * 0.12
    provisao_mitigada = saldo * 0.18

    r1, r2 = st.columns(2)
    r1.metric("Saldo original", moeda(saldo))
    r2.metric("Desconto aplicado", moeda(desconto), f"{desconto_pct}%")
    r3, r4 = st.columns(2)
    r3.metric("Valor final", moeda(valor_final))
    r4.metric("Parcela estimada", moeda(parcela), f"{parcelas}x")

    st.markdown("#### Impacto executivo estimado")
    i1, i2, i3 = st.columns(3)
    i1.metric("Regularização antes da proposta", f"{chance_atual}%")
    i2.metric("Regularização com a proposta", f"{chance_proposta}%", f"+{chance_proposta - chance_atual} p.p.")
    i3.metric("Recuperação preventiva", moeda(valor_final))
    i4, i5 = st.columns(2)
    i4.metric("Custo de cobrança evitável (estim.)", moeda(custo_evitavel))
    i5.metric("Exposição de provisão mitigada (estim.)", moeda(provisao_mitigada))
    st.success(
        f"Valor recuperado antes da inadimplência: {moeda(valor_final)}. "
        "Ação preventiva pode reduzir risco de NPL futuro, custo de cobrança e necessidade de provisão."
    )
    st.warning("Revisão humana obrigatória: esta proposta é apenas uma simulação para o case.")
    if st.button("Gerar proposta demonstrativa", type="primary", key=f"proposta_{cliente['nome']}"):
        st.toast("Proposta demonstrativa gerada para revisão humana.")


def aplicar_estilo():
    st.markdown(
        """
        <style>
            :root { --agi-blue:#004b93; --agi-blue-dark:#00336d; --agi-lime:#74c900; --ink:#17243a; }
            .stApp { background: #f5f7fb; color: var(--ink); }
            #MainMenu, footer { visibility: hidden; }
            .block-container { max-width: 1280px; padding-top: 1.4rem; padding-bottom: 2.3rem; }
            section[data-testid="stSidebar"] { background: linear-gradient(180deg,#003b79,#00549f); }
            section[data-testid="stSidebar"] * { color: white !important; }
            section[data-testid="stSidebar"] [data-baseweb="select"] > div { background:#fff !important; }
            section[data-testid="stSidebar"] [data-baseweb="select"] > div * { color:#17243a !important; }
            .hero { background: linear-gradient(115deg,#00336d,#0065b6); color:white; padding:28px 32px; border-radius:22px; box-shadow:0 10px 28px rgba(0,61,122,.18); }
            .hero h1 { margin:0 0 7px 0; font-size:clamp(1.45rem, 3vw, 2rem); letter-spacing:-.03em; overflow-wrap:anywhere; }
            .hero p { margin:0; font-size:1.02rem; opacity:.93; overflow-wrap:anywhere; }
            .logo-fallback { font-weight:800; color:#74c900; font-size:1.45rem; padding-top:12px; }
            .eyebrow { color:#5d6a7d; font-size:.72rem; font-weight:800; letter-spacing:.1em; }
            div[data-testid="stMetric"] { background:#fff; padding:15px 16px; border:1px solid #e4eaf2; border-radius:14px; box-shadow:0 3px 12px rgba(26,56,94,.06); min-height:116px; overflow:visible; }
            div[data-testid="stMetric"] label { color:#5c6a7c !important; overflow-wrap:anywhere; white-space:normal !important; }
            div[data-testid="stMetric"] [data-testid="stMetricValue"] { color:#17243a !important; font-weight:750; font-size:clamp(1rem, 1.55vw, 1.7rem); line-height:1.16; white-space:normal !important; overflow-wrap:anywhere; word-break:break-word; }
            div[data-testid="stMetric"] [data-testid="stMetricDelta"] { white-space:normal !important; overflow-wrap:anywhere; }
            .semaforo-card { background:#fff; border:1px solid #e4eaf2; border-radius:18px; padding:22px; text-align:center; height:100%; box-shadow:0 4px 16px rgba(26,56,94,.07); }
            .luzes { display:flex; justify-content:center; gap:18px; margin:19px 0 12px; }
            .luz-wrap { display:flex; flex-direction:column; align-items:center; gap:5px; color:#64748b; font-size:.7rem; font-weight:700; white-space:normal; }
            .luz { width:34px; height:34px; border-radius:50%; opacity:.2; box-shadow:none; transition:.2s; border:4px solid #f1f4f8; }
            .luz.ativo { width:46px; height:46px; opacity:1; border-color:white; margin-top:-6px; box-shadow:0 0 0 4px rgba(0,75,147,.12),0 0 22px currentColor; }
            .risco-atual { font-size:1.55rem; font-weight:850; }
            .risco-descricao { color:#637083; font-size:.85rem; margin-top:3px; }
            .trend-card { background:#fff; border:1px solid #e4eaf2; border-radius:16px; padding:17px 20px; box-shadow:0 3px 12px rgba(26,56,94,.05); }
            .trend-bars { height:104px; display:flex; align-items:flex-end; gap:18px; margin:10px 0 4px; }
            .trend-item { flex:1; height:100%; display:flex; flex-direction:column; align-items:center; justify-content:flex-end; gap:4px; color:#637083; font-size:.7rem; text-align:center; }
            .trend-bar { width:min(44px,70%); border-radius:8px 8px 3px 3px; background:linear-gradient(180deg,#74c900,#0065b6); min-height:16px; }
            .trend-value { color:#003b79; font-weight:850; font-size:.86rem; }
            .trend-note { color:#7a8798; font-size:.72rem; margin-top:8px; }
            .panel { background:#fff; border:1px solid #e4eaf2; border-radius:16px; padding:20px 22px; box-shadow:0 3px 12px rgba(26,56,94,.05); }
            .panel h3 { color:#003b79; margin-top:0; }
            .factor { background:#f4f7fb; border-left:4px solid #74c900; border-radius:6px; padding:10px 12px; margin:8px 0; color:#27364a; display:flex; align-items:center; justify-content:space-between; gap:14px; }
            .factor strong { color:#004b93; white-space:nowrap; font-size:.83rem; }
            .recommendation { background:#e8f2fc; border-left:5px solid #0065b6; border-radius:10px; padding:17px 20px; color:#1d3652; }
            .source-grid { display:grid; grid-template-columns:1fr .8fr 1fr; gap:14px; align-items:stretch; margin-top:12px; }
            .source-card { background:#fff; border:1px solid #dfe8f2; border-radius:14px; padding:16px; color:#23344c; overflow-wrap:anywhere; }
            .source-card h4 { color:#004b93; margin:0 0 8px; }
            .radar-core { background:linear-gradient(145deg,#00336d,#0065b6); color:white; border-radius:14px; padding:18px 12px; display:flex; align-items:center; justify-content:center; text-align:center; font-weight:800; }
            .context-card { grid-column:1 / 4; background:#f0f5fb; border:1px dashed #aabed2; border-radius:14px; padding:14px 18px; color:#29425e; }
            .footer-note { background:#eef3f8; color:#526174; border-radius:12px; padding:16px 19px; font-size:.9rem; overflow-wrap:anywhere; }
            .stMarkdown, .stMarkdown p, .stMarkdown li, .stAlert { overflow-wrap:anywhere; }
            section[data-testid="stSidebar"] .stMarkdown, section[data-testid="stSidebar"] p { overflow-wrap:anywhere; }
            .sim-title { color:#003b79; margin-bottom:2px; }
            @media (max-width: 800px) { .source-grid { grid-template-columns:1fr; } .context-card { grid-column:auto; } .hero h1 { font-size:1.55rem; } .factor { align-items:flex-start; flex-direction:column; gap:4px; } }
        </style>
        """,
        unsafe_allow_html=True,
    )


def main():
    aplicar_estilo()
    clientes = carregar_dados()

    # Sidebar: filtro, pesquisa nativa do selectbox e atualização explícita.
    with st.sidebar:
        st.markdown("## 📡 Radar Agi")
        st.caption("Plataforma interna · dados demonstrativos")
        st.divider()
        nomes = [c["nome"] for c in clientes]
        nome = st.selectbox("Selecione ou pesquise um cliente", nomes)
        analisar = st.button("Analisar cliente", type="primary", use_container_width=True)
        if analisar:
            st.toast("Análise atualizada com os sinais disponíveis.")
        st.divider()
        st.markdown(
            "O **Radar Agi** integra dados internos, bureau de crédito e sinais comportamentais para apoiar o funcionário na tomada de decisão."
        )
        st.caption("Ambiente de demonstração — nenhum dado real é utilizado.")

    cliente = next(c for c in clientes if c["nome"] == nome)
    score, classificacao, descricao, cor, fatores = calcular_risco(cliente)
    principais_impactos = fatores_prioritarios(cliente)[:3]

    logo = Path(__file__).parent / "assets" / "logo_radar_agi.png"
    h_logo, h_hero = st.columns([1, 5], gap="medium")
    with h_logo:
        if logo.exists():
            st.image(str(logo), use_container_width=True)
        else:
            st.markdown("<div class='logo-fallback'>RADAR<br>AGI</div>", unsafe_allow_html=True)
    with h_hero:
        st.markdown(
            """
            <div class='hero'>
              <h1>Radar Agi — Plataforma de Risco Preventivo</h1>
              <p>IA para apoiar decisões de crédito, cobrança e relacionamento antes da inadimplência acontecer.</p>
            </div>
            """,
            unsafe_allow_html=True,
        )

    st.markdown("### Panorama do cliente")
    k1, k2, k3 = st.columns(3)
    k1.metric("Score de risco", f"{score}/100")
    k2.metric("Classificação", classificacao)
    k3.metric("Score bureau", f"{cliente['score_bureau']}/1000")
    k4, k5, k6 = st.columns(3)
    k4.metric("Comprometimento", f"{cliente['comprometimento']}%")
    k5.metric("Saldo devedor", moeda(cliente["saldo_devedor"]))
    k6.metric("Produto principal", cliente["produto"])

    st.progress(score, text=f"Intensidade de risco atual: {score}%")
    esquerda, direita = st.columns([1.05, 1.2], gap="large")
    with esquerda:
        renderizar_semaforo(classificacao, score)
        st.markdown("<br>", unsafe_allow_html=True)
        renderizar_evolucao_risco(score)
        st.markdown("<br>", unsafe_allow_html=True)
        st.markdown("<div class='panel'><h3>Dados principais</h3>", unsafe_allow_html=True)
        a, b, c = st.columns(3)
        a.metric("Idade", f"{cliente['idade']} anos")
        b.metric("Perfil", cliente["tipo"])
        c.metric("Relacionamento", f"{cliente['relacionamento_meses']} meses")
        d, e, f = st.columns(3)
        d.metric("Uso do limite", f"{cliente['uso_limite']}%")
        e.metric("Queda de movimentação", f"{cliente['queda_movimentacao']}%")
        f.metric("Consultas recentes", cliente["consultas"])
        st.markdown("</div>", unsafe_allow_html=True)
    with direita:
        st.markdown("<div class='panel'><h3>Como a IA leu esse cliente</h3>", unsafe_allow_html=True)
        st.write(
            f"A IA comparou dados internos, informações de bureau e sinais de comportamento. "
            f"O risco foi classificado como **{classificacao}** porque foram encontrados os seguintes sinais:"
        )
        if principais_impactos:
            for pontos, fator in principais_impactos:
                st.markdown(f"<div class='factor'><span>{fator}</span><strong>+{pontos} pts</strong></div>", unsafe_allow_html=True)
        else:
            st.markdown("<div class='factor'><span>Sinais financeiros e comportamentais dentro de faixas estáveis</span><strong>0 pts</strong></div>", unsafe_allow_html=True)
        st.markdown("</div>", unsafe_allow_html=True)
        st.markdown("<br>", unsafe_allow_html=True)
        acoes = "".join(f"<li>{acao}</li>" for acao in recomendar_acao(classificacao))
        st.markdown(
            f"<div class='recommendation'><strong>Recomendação automática · {descricao}</strong><ul>{acoes}</ul></div>",
            unsafe_allow_html=True,
        )
        if classificacao in ("Laranja", "Vermelho"):
            st.warning("Revisão humana necessária antes de qualquer ação de crédito ou cobrança.")

    if classificacao in ("Laranja", "Vermelho"):
        st.divider()
        simular_condicao_especial(cliente)

    st.divider()
    st.markdown("### Fontes integradas pelo Radar Agi")
    st.markdown(
        """
        <div class='source-grid'>
          <div class='source-card'><h4>Dados internos do Agibank</h4>Histórico de pagamento<br>Uso de limite<br>Movimentação de conta<br>Relacionamento e renegociação</div>
          <div class='radar-core'>RADAR AGI<br><span style='font-size:.78rem;font-weight:500;'>IA de risco preventivo</span></div>
          <div class='source-card'><h4>Bureau de crédito</h4>Score e Cadastro Positivo<br>Dívidas vencidas<br>Consultas recentes ao CPF<br>Registros negativos</div>
          <div class='context-card'><strong>Dados de contexto</strong> &nbsp;·&nbsp; Idade &nbsp;·&nbsp; Renda &nbsp;·&nbsp; Tipo de vínculo &nbsp;·&nbsp; Localidade &nbsp;·&nbsp; Pressão econômica regional</div>
        </div>
        """,
        unsafe_allow_html=True,
    )

    st.markdown("<br>", unsafe_allow_html=True)
    st.markdown(
        "<div class='footer-note'><strong>Importante:</strong> esta é uma simulação conceitual com dados fictícios. Em uma aplicação real, o modelo precisaria seguir LGPD, governança de crédito, validação humana, auditoria de viés e critérios regulatórios.</div>",
        unsafe_allow_html=True,
    )


if __name__ == "__main__":
    main()
