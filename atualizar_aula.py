import sqlite3
import pandas as pd

def marcar_concluida():
    # 1. Conecta ao banco de dados
    conn = sqlite3.connect('estudos_fabio.db')
    
    # 2. Busca as próximas 3 aulas pendentes de CADA semestre separadamente
    # O LIMIT 3 ajuda a não poluir o terminal, mostrando apenas o que é imediato
    query_1sem = "SELECT id, disciplina, titulo_aula, data_planejada FROM cronograma_1semestre WHERE status = 'Pendente' LIMIT 3"
    query_3sem = "SELECT id, disciplina, titulo_aula, data_planejada FROM cronograma_3semestre WHERE status = 'Pendente' LIMIT 3"
    
    # pd.read_sql_query executa o SQL e já transforma o resultado num DataFrame do Pandas
    df_1sem = pd.read_sql_query(query_1sem, conn)
    df_3sem = pd.read_sql_query(query_3sem, conn)
    
    # 3. Verifica se tem alguma coisa para estudar
    if df_1sem.empty and df_3sem.empty:
        print("🎉 Parabéns! Nenhuma aula pendente encontrada em nenhum semestre.")
        conn.close()
        return

    # 4. Converte as datas para o padrão brasileiro (DD/MM/YYYY) para exibição no terminal
    if not df_1sem.empty:
        df_1sem['data_planejada'] = pd.to_datetime(df_1sem['data_planejada']).dt.strftime('%d/%m/%Y')
    if not df_3sem.empty:
        df_3sem['data_planejada'] = pd.to_datetime(df_3sem['data_planejada']).dt.strftime('%d/%m/%Y')

    # 5. Imprime as tabelas organizadas no terminal
    print("\n" + "="*40)
    print("      PRÓXIMAS AULAS PENDENTES")
    print("="*40)
    
    if not df_1sem.empty:
        print("\n[ 1º SEMESTRE (REVISÃO) ]")
        # to_string(index=False) esconde aquela numeração padrão do Pandas, deixando só o ID do banco
        print(df_1sem.to_string(index=False))
        
    if not df_3sem.empty:
        print("\n[ 3º SEMESTRE (ATUAL) ]")
        print(df_3sem.to_string(index=False))
        
    print("-" * 40)
    
    # 6. Interação com o usuário (Recebe as informações para o UPDATE)
    # Primeiro perguntamos o semestre para saber em qual tabela mexer
    semestre = input("\nQual semestre você quer atualizar? (Digite 1 ou 3, ou Enter para sair): ")
    
    # Validação simples para evitar erros de digitação
    if semestre not in ['1', '3']:
        print("Operação cancelada. Nenhum dado foi alterado.")
        conn.close()
        return

    # Pergunta qual o ID específico daquela tabela
    id_aula = input(f"Digite o ID da aula do {semestre}º Semestre que você assistiu: ")
    
    # Verifica se o que foi digitado é realmente um número
    if id_aula.isdigit():
        cursor = conn.cursor()
        
        # Monta o nome da tabela dinamicamente usando f-string do Python
        tabela_alvo = f"cronograma_{semestre}semestre"
        
        # 7. Executa o UPDATE no banco de dados
        # O '?' protege o banco contra SQL Injection (uma boa prática de segurança)
        sql_update = f"UPDATE {tabela_alvo} SET status = 'Concluído' WHERE id = ?"
        cursor.execute(sql_update, (int(id_aula),))
        
        # Efetiva a gravação no arquivo do banco
        conn.commit()
        
        # 8. cursor.rowcount diz quantas linhas foram afetadas pelo comando anterior
        if cursor.rowcount > 0:
            print(f"\n✅ Show! Aula com ID {id_aula} do {semestre}º Semestre marcada como 'Concluída'.")
        else:
            print(f"\n⚠️ O ID {id_aula} não foi encontrado como 'Pendente' no {semestre}º Semestre.")
            
    else:
        print("\n❌ ID inválido. Você deve digitar apenas números.")
            
    # Sempre fechar a conexão no final!
    conn.close()

# Garante que a função só rode se o arquivo for executado diretamente
if __name__ == "__main__":
    marcar_concluida()