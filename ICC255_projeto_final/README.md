# Assistente de doenças em plantas — ICC255
Hana Yasmim Serrão da Silva

## Como executar
Abra notebook.ipynb no Colab e execute as células. Para usar o Gemini, configure o segredo GEMINI_API_KEY e ative a opção EXECUTAR_API. Para consultar nomes no NCBI, ative CONSULTAR_NCBI.

No terminal, instale pandas e execute:

    python skills/fitodiagnostico/agente.py --avaliar
    python skills/fitodiagnostico/agente.py --texto "Banana com estrias marrons"
    python skills/fitodiagnostico/agente.py --taxonomia "Moniliophthora perniciosa"

## OpenClaw
Copie skills/fitodiagnostico para a pasta skills do workspace. Execute openclaw skills list e teste em uma nova sessão. A integração não foi executada.

## Resultados
Os testes locais usam descrições fictícias. O arquivo resultados.json mantém os resultados anteriores e resultados_locais_50.json contém a nova execução local. A consulta NCBI foi implementada, mas não pôde ser confirmada por falta de conexão. Não há diagnóstico definitivo.
