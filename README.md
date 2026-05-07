# 📚 Cronograma de Estudos - Senac

Este repositório contém um sistema simples e prático desenvolvido em Python para gerenciar minha rotina de estudos do curso de Análise de Sistemas e Ciência de Dados.

O objetivo do projeto é estruturar em um banco de dados a minha agenda, conciliando as aulas de revisão do 1º semestre com as disciplinas do 3º semestre e futuramente o 2º e 4º semestres. Subi para o GitHub para ter a facilidade de clonar e rodar o sistema em qualquer lugar, seja no meu Linux em casa ou no tempo livre no hospital.

## 🛠️ Tecnologias Utilizadas

* **Python 3**
* **SQLite3** (Banco de dados embutido)
* **Pandas** (Para manipulação dos dados e formatação)

## 📁 Estrutura do Projeto

* `aulas.py`: Script de configuração inicial. Cria o banco de dados `estudos_fabio.db`, cria as tabelas separadas por semestre e insere o cronograma de aulas de forma rotacionada (para não saturar com uma matéria só). **Deve ser rodado apenas uma vez.**
* `atualizar_aula.py`: Script interativo de terminal. Exibe as próximas aulas pendentes de cada semestre e permite usar comandos SQL (`UPDATE`) para marcar uma aula específica como concluída.
* `gerar_relatorio.py`: Lê o banco atualizado, calcula a porcentagem de progresso e gera um arquivo `agenda_estudos.txt` formatado com as datas no padrão BR e indicando com um `✅` o que já foi finalizado.

