import sqlite3

conn = sqlite3.connect('estudos_fabio.db')
cursor = conn.cursor()

# ==========================================
# 1º SEMESTRE (REVISÃO ROTACIONADA)
# ==========================================
cursor.execute('''
CREATE TABLE IF NOT EXISTS cronograma_1semestre (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    disciplina TEXT,
    titulo_aula TEXT,
    status TEXT DEFAULT 'Pendente',
    data_planejada DATE
)
''')

# Aulas do 1º Semestre intercaladas (Infra -> Fundamentos -> Pensamento -> Pesquisa)
aulas_1sem_rotacionadas = [
    ('Infraestrutura de TI', 'WEBAULA01 - Apresentação e Infra', '2026-05-08'),
    ('Fundamentos da Administração', 'Web01: Unidade 01 – Aulas 01 - 02', '2026-05-09'),
    ('Pensamento Computacional', 'Web01: Unidade 1 – Aulas 1 e 2', '2026-05-11'),
    ('Pesquisa, Tecnologia e Sociedade', 'Boas-vindas Professor', '2026-05-12'),
    ('Infraestrutura de TI', 'WEBAULA02 - Servidor e Data Center', '2026-05-13'),
    ('Fundamentos da Administração', 'Web02: Unidade 01 – Aula(s) 01', '2026-05-14'),
    ('Pensamento Computacional', 'Web02: Unidades 2 e 3 – Aulas 3, 4 e 5', '2026-05-15'),
    ('Pesquisa, Tecnologia e Sociedade', 'Web02: Unidade 1 – Aula(s) 1 e 2', '2026-05-16'),
    ('Infraestrutura de TI', 'WEBAULA03 - Sistemas Operacionais', '2026-05-18'),
    ('Fundamentos da Administração', 'Web03: Unidade 02 – Aula 03 - 04', '2026-05-19'),
    ('Pensamento Computacional', 'Web03: Unidades 3 e 4 – Aulas 6 e 7', '2026-05-20'),
    ('Pesquisa, Tecnologia e Sociedade', 'Web03: Unidade 2 – Aula(s) 3 e 4', '2026-05-21'),
    ('Infraestrutura de TI', 'WEBAULA04 - Comunicação e Redes', '2026-05-22'),
    ('Fundamentos da Administração', 'Web04: Unidade 03 – Aulas 05 - 06', '2026-05-23'),
    ('Pensamento Computacional', 'Web04: Unidade 4 – Aula 08', '2026-05-25'),
    ('Pesquisa, Tecnologia e Sociedade', 'Web04: Unidade 3 – Aula(s) 5 e 6', '2026-05-26'),
    ('Infraestrutura de TI', 'WEBAULA05 - Virtualização e Cloud Computing', '2026-05-27'),
    ('Fundamentos da Administração', 'Web05: Unidade 04 – Aulas 07 -08', '2026-05-28'),
    ('Pensamento Computacional', 'Web05: Unidade 4 – Aula 8 (Extra)', '2026-05-29'),
    ('Pesquisa, Tecnologia e Sociedade', 'Web05: Unidade 4 – Aula(s) 7 e 8', '2026-05-30'),
    ('Infraestrutura de TI', 'WEBAULA06 - Dúvidas e revisão', '2026-06-01')
]

cursor.execute('CREATE TABLE cronograma_1semestre (id INTEGER PRIMARY KEY AUTOINCREMENT, disciplina TEXT, titulo_aula TEXT, status TEXT DEFAULT "Pendente", data_planejada DATE)')
cursor.executemany('INSERT INTO cronograma_1semestre(disciplina, titulo_aula, data_planejada) VALUES (?, ?, ?)', aulas_1sem_rotacionadas)

# ==========================================
# 3º SEMESTRE (ATUAL ROTACIONADO)
# ==========================================
cursor.execute('''
CREATE TABLE IF NOT EXISTS cronograma_3semestre (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    disciplina TEXT,
    titulo_aula TEXT,
    status TEXT DEFAULT 'Pendente',
    data_planejada DATE
)
''')

# Aulas do 3º Semestre intercaladas (BD -> Ética -> Gestão -> PI -> LIBRAS)
aulas_3sem_rotacionadas = [
    ('Banco de Dados', 'WEBAULA01 - Apresentação e Objetivo', '2026-05-08'),
    ('Ética e Cidadania', 'Web01: Unidade 01 - Aula 01', '2026-05-09'),
    ('Gestão Ágil', 'Web01: Boas Vindas', '2026-05-11'),
    ('Projeto Integrador', 'Web 01 - Boas-vindas', '2026-05-12'),
    ('LIBRAS', 'Web01: Boas-vindas', '2026-05-13'),
    ('Banco de Dados', 'WEBAULA02 - Projeto Lógico e MER', '2026-05-14'),
    ('Ética e Cidadania', 'Web02: Unidade 01 e 02', '2026-05-15'),
    ('Gestão Ágil', 'Web02', '2026-05-16'),
    ('Projeto Integrador', 'Web 02 - Orientações', '2026-05-18'),
    ('LIBRAS', 'Web02: Aulas 05-07', '2026-05-19'),
    ('Banco de Dados', 'WEBAULA03 - Normalização', '2026-05-20'),
    ('Ética e Cidadania', 'Web03', '2026-05-21'),
    ('Gestão Ágil', 'Web03', '2026-05-22'),
    ('Projeto Integrador', 'Web 03 - Orientações', '2026-05-23'),
    ('LIBRAS', 'Web03: Aulas 08-10', '2026-05-25'),
    ('Banco de Dados', 'WEBAULA04 - Projeto Físico', '2026-05-26'),
    ('Projeto Integrador', 'Web 1 - Segunda Etapa', '2026-05-27'),
    ('LIBRAS', 'Web04: Aulas 11-13', '2026-05-28'),
    ('Banco de Dados', 'WEBAULA05 - Algebra Relacional', '2026-05-29'),
    ('Projeto Integrador', 'Web 2 - Segunda Etapa', '2026-05-30'),
    ('LIBRAS', 'Web05: Aulas 14-16', '2026-06-01'),
    ('Banco de Dados', 'WEBAULA06 - Segurança e Programação', '2026-06-02')
]

cursor.execute('CREATE TABLE cronograma_3semestre (id INTEGER PRIMARY KEY AUTOINCREMENT, disciplina TEXT, titulo_aula TEXT, status TEXT DEFAULT "Pendente", data_planejada DATE)')
cursor.executemany('INSERT INTO cronograma_3semestre (disciplina, titulo_aula, data_planejada) VALUES (?, ?, ?)', aulas_3sem_rotacionadas)

conn.commit()
conn.close()

print("Banco recriado com sucesso! Aulas agora estão rotacionadas para não cansar a mente.")