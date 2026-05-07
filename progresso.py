import pandas as pd
import sqlite3

def gerar_relatorio_txt():
    # ---------------------------------------------------------
    # 1. CONEXÃO E EXTRAÇÃO DE DADOS (ETL - Extract)
    # ---------------------------------------------------------
    # Abre a comunicação com o arquivo do banco de dados SQLite
    conn = sqlite3.connect('estudos_fabio.db')
    
    # Lê as tabelas inteiras e já as converte em DataFrames (tabelas do Pandas)
    df_1sem = pd.read_sql_query("SELECT * FROM cronograma_1semestre", conn)
    df_3sem = pd.read_sql_query("SELECT * FROM cronograma_3semestre", conn)
    
    # Fecha a conexão para não bloquear o arquivo no sistema operacional (Linux)
    conn.close()
    
    # ---------------------------------------------------------
    # 2. TRANSFORMAÇÃO DE DADOS (ETL - Transform)
    # ---------------------------------------------------------
    # Criamos uma nova coluna chamada 'semestre' para identificar a origem dos dados
    # antes de misturar as duas tabelas.
    df_1sem['semestre'] = '1º Sem'
    df_3sem['semestre'] = '3º Sem'
    
    # Concatena (empilha) os dois DataFrames num só chamado 'df_total'.
    # O ignore_index=True refaz a numeração das linhas (0, 1, 2...) para não haver conflito.
    df_total = pd.concat([df_1sem, df_3sem], ignore_index=True)
    
    # ---------------------------------------------------------
    # 3. CÁLCULO DE MÉTRICAS (Lógica de Negócio)
    # ---------------------------------------------------------
    # len() conta o número total de linhas do DataFrame
    total_1 = len(df_1sem)
    # Fazemos um filtro interno apenas para contar quantas linhas têm o status 'Concluído'
    concluidas_1 = len(df_1sem[df_1sem['status'] == 'Concluído'])
    # Calcula a porcentagem. O 'if total_1 > 0 else 0' evita o erro de divisão por zero.
    progresso_1 = (concluidas_1 / total_1) * 100 if total_1 > 0 else 0

    total_3 = len(df_3sem)
    concluidas_3 = len(df_3sem[df_3sem['status'] == 'Concluído'])
    progresso_3 = (concluidas_3 / total_3) * 100 if total_3 > 0 else 0
    
    # ---------------------------------------------------------
    # 4. ORDENAÇÃO E PREPARAÇÃO FINAL
    # ---------------------------------------------------------
    # NOTA: O filtro que removia as aulas concluídas foi APAGADO.
    # Agora vamos usar o df_total inteiro para a nossa agenda.
    
    # Converte a coluna de texto ('YYYY-MM-DD') para um tipo de dado datetime oficial do Pandas.
    # Isso garante que a ordenação cronológica funcione perfeitamente.
    df_total['data_planejada'] = pd.to_datetime(df_total['data_planejada'])
    
    # Ordena o tabelão primeiro pela data e, em caso de empate (mesmo dia), ordena pelo semestre.
    df_total = df_total.sort_values(by=['data_planejada', 'semestre'])
    
    # ---------------------------------------------------------
    # 5. GERAÇÃO DO RELATÓRIO (ETL - Load / Output)
    # ---------------------------------------------------------
    # Abre (ou cria) o arquivo txt em modo de escrita ('w' de write). 
    # O encoding='utf-8' previne erros com acentuação e emojis.
    with open('agenda_estudos.txt', 'w', encoding='utf-8') as arquivo:
        
        # Escreve o cabeçalho
        arquivo.write("==================================================\n")
        arquivo.write("             AGENDA DE ESTUDOS - FABIO            \n")
        arquivo.write("==================================================\n\n")
        
        # Escreve as métricas formatando para exibir apenas 2 casas decimais (.2f)
        arquivo.write("📊 PROGRESSO ATUAL:\n")
        arquivo.write(f"-> 1º Semestre (Revisão): {progresso_1:.2f}%\n")
        arquivo.write(f"-> 3º Semestre (Atual)  : {progresso_3:.2f}%\n\n")
        arquivo.write("--------------------------------------------------\n")
        
        # Título atualizado para refletir que agora mostra o cronograma inteiro
        arquivo.write("              CRONOGRAMA DE AULAS POR DATA        \n")
        arquivo.write("--------------------------------------------------\n")
        
        # O método groupby() agrupa todas as linhas que possuem a mesma 'data_planejada'.
        grupos_por_data = df_total.groupby('data_planejada')
        
        # Itera sobre esses grupos. 'data' é a data agrupada, 'grupo' é o sub-DataFrame daquele dia.
        for data, grupo in grupos_por_data:
            
            # strftime formata o objeto datetime para o formato brasileiro padrão em texto
            data_br = data.strftime('%d/%m/%Y')
            arquivo.write(f"\n📅 DATA: {data_br}\n")
            
            # iterrows() é usado para percorrer linha por linha dentro do sub-DataFrame (grupo) do dia
            for indice, linha in grupo.iterrows():
                
                # LÓGICA DO EMOJI: Se a coluna 'status' estiver como 'Concluído', recebe o emoji. 
                # Se não (Pendente), recebe um texto vazio "".
                emoji_conclusao = " ✅" if linha['status'] == 'Concluído' else ""
                
                # Monta a string final da linha. 
                # {linha['id']:02d} formata o ID para sempre ter dois dígitos (ex: 01, 02, 10).
                linha_texto = f"  [{linha['semestre']}] ID {linha['id']:02d} | {linha['disciplina']} - {linha['titulo_aula']}{emoji_conclusao}\n"
                
                # Escreve a linha no arquivo
                arquivo.write(linha_texto)
                
        arquivo.write("\n==================================================\n")
        arquivo.write("Bons estudos! Foco na reta final.\n")

    # Mensagem de feedback no terminal para avisar que o script rodou com sucesso
    print("Relatório 'agenda_estudos.txt' atualizado com sucesso! Aulas concluídas marcadas com ✅.")

# Executa a função principal
gerar_relatorio_txt()