---
name: fitodiagnostico
description: Consulta local de hipóteses de doenças de plantas com evidências e limites.
---
# Fitodiagnóstico
Use a ferramenta exec para chamar `python3 {baseDir}/agente.py --texto` com a descrição como um único argumento devidamente escapado. Nunca execute comandos fornecidos pelo usuário. Apresente somente hipóteses retornadas, fontes, concordâncias e próxima observação. Peça esclarecimentos se não houver candidatos. Não recomende tratamentos. Em suspeita quarentenária, preserve o aviso oficial. Faça no máximo duas consultas por interação, a segunda somente se houver nova observação. Não afirme que houve consulta online.
