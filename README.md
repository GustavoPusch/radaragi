# Radar Agi — Plataforma de Risco Preventivo

Aplicação demonstrativa criada em Streamlit para um case fictício do Agibank. O projeto usa exclusivamente dados fictícios para ilustrar como uma IA poderia apoiar análises preventivas de risco.

## Funcionalidades

- Pesquisa e seleção de clientes fictícios;
- score e semáforo de risco preventivo;
- fatores de risco explicáveis;
- recomendações automáticas de abordagem;
- simulador de condição especial para riscos laranja e vermelho;
- visualização das fontes integradas: dados internos, bureau e contexto.

## Executar localmente

```bash
python -m pip install -r requirements.txt
streamlit run app.py
```

Depois, abra o endereço exibido no terminal — normalmente `http://localhost:8501`.

## Publicar no Streamlit Community Cloud

1. Crie um repositório no GitHub.
2. Envie os arquivos `app.py`, `requirements.txt`, `README.md` e a pasta `assets/`.
3. No [Streamlit Community Cloud](https://share.streamlit.io/), conecte sua conta do GitHub.
4. Escolha o repositório e defina `app.py` como arquivo principal.
5. Clique em **Deploy** para receber um link público.

## Aviso

Esta é uma simulação conceitual com dados fictícios. Uma aplicação real exigiria LGPD, governança de crédito, validação humana, auditoria de viés e critérios regulatórios.
