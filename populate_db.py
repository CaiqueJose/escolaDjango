#!/usr/bin/env python
# -*- coding: utf-8 -*-
"""
Script para popular o banco de dados com registros de exemplo.
Cria 5 registros para cada tabela do projeto.

Uso:
    python populate_db.py
"""

import os
import sys
import django
from datetime import date

# Setup do Django
os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'config.settings')
django.setup()

# Imports dos models
from app.models import (
    areaSaber, Ocupacao, Periodo, tipoAvaliacao, Turma, UF,
    Cidade, Instituicao, Pessoa, Curso, Aluno, Disciplina,
    Ocorrencia, Avaliacao, Frequencia, Matricula
)

def populate_areas_saber():
    """Cria 5 áreas do saber"""
    print("Criando Áreas do Saber...")
    areas = [
        "Ciências Exatas e da Terra",
        "Ciências Humanas",
        "Ciências Biológicas e da Saúde",
        "Tecnologia da Informação",
        "Artes e Design"
    ]
    
    for nome in areas:
        areaSaber.objects.get_or_create(nome=nome)
    
    print(f"[OK] {areaSaber.objects.count()} áreas criadas")

def populate_ocupacoes():
    """Cria 5 ocupações"""
    print("Criando Ocupações...")
    ocupacoes = [
        "Estudante",
        "Desenvolvedor de Software",
        "Professor",
        "Médico",
        "Designer Gráfico"
    ]
    
    for nome in ocupacoes:
        Ocupacao.objects.get_or_create(nome=nome)
    
    print(f"[OK] {Ocupacao.objects.count()} ocupações criadas")

def populate_periodos():
    """Cria 5 períodos"""
    print("Criando Períodos...")
    periodos = [
        "1º Semestre 2024",
        "2º Semestre 2024",
        "1º Semestre 2025",
        "2º Semestre 2025",
        "Anual 2024"
    ]
    
    for nome in periodos:
        Periodo.objects.get_or_create(nome=nome)
    
    print(f"[OK] {Periodo.objects.count()} períodos criados")

def populate_tipos_avaliacao():
    """Cria 5 tipos de avaliação"""
    print("Criando Tipos de Avaliação...")
    tipos = [
        "Prova Escrita",
        "Prova Prática",
        "Trabalho em Grupo",
        "Seminário",
        "Projeto Final"
    ]
    
    for nome in tipos:
        tipoAvaliacao.objects.get_or_create(nome=nome)
    
    print(f"[OK] {tipoAvaliacao.objects.count()} tipos de avaliação criados")

def populate_turmas():
    """Cria 5 turmas"""
    print("Criando Turmas...")
    turmas_data = [
        ("Turma A", "Matutino"),
        ("Turma B", "Vespertino"),
        ("Turma C", "Noturno"),
        ("Turma D", "Integral"),
        ("Turma E", "EAD")
    ]
    
    for nome, turno in turmas_data:
        Turma.objects.get_or_create(nome=nome, turno=turno)
    
    print(f"[OK] {Turma.objects.count()} turmas criadas")

def populate_ufs():
    """Cria 5 UFs"""
    print("Criando UFs...")
    ufs = ["SP", "RJ", "MG", "RS", "BA"]
    
    for nome in ufs:
        UF.objects.get_or_create(nome=nome)
    
    print(f"[OK] {UF.objects.count()} UFs criadas")

def populate_cidades():
    """Cria 5 cidades"""
    print("Criando Cidades...")
    cidades_data = [
        ("São Paulo", "SP"),
        ("Rio de Janeiro", "RJ"),
        ("Belo Horizonte", "MG"),
        ("Porto Alegre", "RS"),
        ("Salvador", "BA")
    ]
    
    for nome_cidade, uf_sigla in cidades_data:
        uf = UF.objects.get(nome=uf_sigla)
        Cidade.objects.get_or_create(nome=nome_cidade, uf=uf)
    
    print(f"[OK] {Cidade.objects.count()} cidades criadas")

def populate_instituicoes():
    """Cria 5 instituições"""
    print("Criando Instituições...")
    instituicoes_data = [
        ("Universidade Federal de Itajubá", "https://unifei.edu.br", "(35) 3629-1000", "São Paulo"),
        ("Universidade Federal do Rio de Janeiro", "https://ufrj.br", "(21) 3938-9600", "Rio de Janeiro"),
        ("Universidade Federal de Minas Gerais", "https://ufmg.br", "(31) 3409-4000", "Belo Horizonte"),
        ("Universidade Federal do Rio Grande do Sul", "https://ufrgs.br", "(51) 3308-3333", "Porto Alegre"),
        ("Universidade Federal da Bahia", "https://ufba.br", "(71) 3283-7100", "Salvador")
    ]
    
    for nome, site, telefone, nome_cidade in instituicoes_data:
        cidade = Cidade.objects.filter(nome=nome_cidade).first()
        Instituicao.objects.get_or_create(
            nome=nome,
            defaults={'site': site, 'telefone': telefone, 'cidade': cidade}
        )
    
    print(f"[OK] {Instituicao.objects.count()} instituições criadas")

def populate_pessoas():
    """Cria 5 pessoas"""
    print("Criando Pessoas...")
    # Usando CPFs menores para compatibilidade com IntegerField (max 2147483647)
    pessoas_data = [
        ("João Silva Santos", "José Silva", "Maria Santos Silva", 123456789, "2000-03-15", "joao.silva@email.com", "São Paulo", "Estudante"),
        ("Ana Paula Oliveira", "Carlos Oliveira", "Fernanda Paula", 987654321, "1999-07-22", "ana.oliveira@email.com", "Rio de Janeiro", "Desenvolvedor de Software"),
        ("Pedro Henrique Costa", "Roberto Costa", "Juliana Henrique", 111222333, "2001-11-08", "pedro.costa@email.com", "Belo Horizonte", "Estudante"),
        ("Mariana Souza Lima", "Fernando Souza", "Patrícia Lima", 555666777, "1998-05-30", "mariana.lima@email.com", "Porto Alegre", "Professor"),
        ("Lucas Rodrigues Alves", "Marcos Rodrigues", "Beatriz Alves", 999888777, "2002-01-18", "lucas.alves@email.com", "Salvador", "Designer Gráfico")
    ]
    
    for nome, nome_pai, nome_mae, cpf, data_nasc, email, nome_cidade, nome_ocupacao in pessoas_data:
        cidade = Cidade.objects.filter(nome=nome_cidade).first()
        ocupacao = Ocupacao.objects.filter(nome=nome_ocupacao).first()
        
        Pessoa.objects.get_or_create(
            cpf=cpf,
            defaults={
                'nome': nome,
                'nome_pai': nome_pai,
                'nome_mae': nome_mae,
                'data_nasc': data_nasc,
                'email': email,
                'cidade': cidade,
                'ocupacao': ocupacao
            }
        )
    
    print(f"[OK] {Pessoa.objects.count()} pessoas criadas")

def populate_cursos():
    """Cria 5 cursos"""
    print("Criando Cursos...")
    cursos_data = [
        ("Engenharia de Software", 3600, 48, "Tecnologia da Informação", "Universidade Federal de Itajubá"),
        ("Medicina", 7200, 72, "Ciências Biológicas e da Saúde", "Universidade Federal do Rio de Janeiro"),
        ("Direito", 4000, 60, "Ciências Humanas", "Universidade Federal de Minas Gerais"),
        ("Design Gráfico", 2800, 36, "Artes e Design", "Universidade Federal do Rio Grande do Sul"),
        ("Administração", 3200, 48, "Ciências Humanas", "Universidade Federal da Bahia")
    ]
    
    for nome, carga, duracao, nome_area, nome_inst in cursos_data:
        area = areaSaber.objects.filter(nome=nome_area).first()
        instituicao = Instituicao.objects.filter(nome=nome_inst).first()
        
        Curso.objects.get_or_create(
            nome=nome,
            defaults={
                'carga_horaria_total': carga,
                'duracao_meses': duracao,
                'areaSaber': area,
                'instituicao': instituicao
            }
        )
    
    print(f"[OK] {Curso.objects.count()} cursos criados")

def populate_alunos():
    """Cria 5 alunos"""
    print("Criando Alunos...")
    alunos_data = [
        ("João Silva Santos", "20240001", "Turma A", "Engenharia de Software", "Universidade Federal de Itajubá"),
        ("Ana Paula Oliveira", "20240002", "Turma B", "Medicina", "Universidade Federal do Rio de Janeiro"),
        ("Pedro Henrique Costa", "20240003", "Turma C", "Direito", "Universidade Federal de Minas Gerais"),
        ("Mariana Souza Lima", "20240004", "Turma D", "Design Gráfico", "Universidade Federal do Rio Grande do Sul"),
        ("Lucas Rodrigues Alves", "20240005", "Turma E", "Administração", "Universidade Federal da Bahia")
    ]
    
    for nome, matricula, nome_turma, nome_curso, nome_inst in alunos_data:
        turma = Turma.objects.filter(nome=nome_turma).first()
        curso = Curso.objects.filter(nome=nome_curso).first()
        instituicao = Instituicao.objects.filter(nome=nome_inst).first()
        
        Aluno.objects.get_or_create(
            numeroMatricula=matricula,
            defaults={
                'nome': nome,
                'turma': turma,
                'curso': curso,
                'instituicao': instituicao
            }
        )
    
    print(f"[OK] {Aluno.objects.count()} alunos criados")

def populate_disciplinas():
    """Cria 5 disciplinas"""
    print("Criando Disciplinas...")
    disciplinas_data = [
        ("Algoritmos e Estruturas de Dados", "Tecnologia da Informação", "Engenharia de Software"),
        ("Anatomia Humana", "Ciências Biológicas e da Saúde", "Medicina"),
        ("Direito Constitucional", "Ciências Humanas", "Direito"),
        ("Tipografia Digital", "Artes e Design", "Design Gráfico"),
        ("Gestão de Pessoas", "Ciências Humanas", "Administração")
    ]
    
    for nome, nome_area, nome_curso in disciplinas_data:
        area = areaSaber.objects.filter(nome=nome_area).first()
        curso = Curso.objects.filter(nome=nome_curso).first()
        
        Disciplina.objects.get_or_create(
            nome=nome,
            defaults={
                'areaSaber': area,
                'curso': curso
            }
        )
    
    print(f"[OK] {Disciplina.objects.count()} disciplinas criadas")

def populate_ocorrencias():
    """Cria 5 ocorrências"""
    print("Criando Ocorrências...")
    pessoas = list(Pessoa.objects.all()[:5])
    cursos = list(Curso.objects.all()[:5])
    disciplinas = list(Disciplina.objects.all()[:5])
    
    ocorrencias_data = [
        ("Falta injustificada em prova", "2024-03-15"),
        ("Comportamento inadequado em sala", "2024-04-20"),
        ("Não entregou trabalho final", "2024-05-10"),
        ("Uso de celular durante a aula", "2024-06-05"),
        ("Atraso recorrente nas aulas", "2024-07-12")
    ]
    
    for i, (descricao, data) in enumerate(ocorrencias_data):
        Ocorrencia.objects.get_or_create(
            descricao=descricao,
            defaults={
                'data': data,
                'curso': cursos[i],
                'disciplina': disciplinas[i],
                'pessoa': pessoas[i]
            }
        )
    
    print(f"[OK] {Ocorrencia.objects.count()} ocorrências criadas")

def populate_avaliacoes():
    """Cria 5 avaliações"""
    print("Criando Avaliações...")
    cursos = list(Curso.objects.all()[:5])
    disciplinas = list(Disciplina.objects.all()[:5])
    tipos = list(tipoAvaliacao.objects.all()[:5])
    
    avaliacoes_data = [
        "Avaliação 1 - Algoritmos",
        "Prova Prática de Anatomia",
        "Trabalho sobre Constituição",
        "Projeto de Tipografia",
        "Seminário de Gestão"
    ]
    
    for i, descricao in enumerate(avaliacoes_data):
        Avaliacao.objects.get_or_create(
            descricao=descricao,
            defaults={
                'curso': cursos[i],
                'disciplina': disciplinas[i],
                'avaliacaoTipo': tipos[i]
            }
        )
    
    print(f"[OK] {Avaliacao.objects.count()} avaliações criadas")

def populate_frequencias():
    """Cria 5 frequências"""
    print("Criando Frequências...")
    pessoas = list(Pessoa.objects.all()[:5])
    cursos = list(Curso.objects.all()[:5])
    disciplinas = list(Disciplina.objects.all()[:5])
    
    faltas = [2, 0, 5, 1, 3]
    
    for i in range(5):
        Frequencia.objects.get_or_create(
            curso=cursos[i],
            disciplina=disciplinas[i],
            pessoa=pessoas[i],
            defaults={'numero_faltas': faltas[i]}
        )
    
    print(f"[OK] {Frequencia.objects.count()} frequências criadas")

def populate_matriculas():
    """Cria 5 matrículas"""
    print("Criando Matrículas...")
    pessoas = list(Pessoa.objects.all()[:5])
    cursos = list(Curso.objects.all()[:5])
    instituicoes = list(Instituicao.objects.all()[:5])
    
    # Usando valores numéricos temporários (ano) devido ao campo ser IntegerField
    datas_inicio = [2024, 2024, 2024, 2024, 2024]
    datas_fim = [2028, 2030, 2029, 2027, 2028]
    
    for i in range(5):
        Matricula.objects.get_or_create(
            instituicao=instituicoes[i],
            curso=cursos[i],
            pessoa=pessoas[i],
            defaults={
                'data_inicio': datas_inicio[i],
                'previsao_termino': datas_fim[i]
            }
        )
    
    print(f"[OK] {Matricula.objects.count()} matrículas criadas")

def main():
    """Função principal que executa todas as populações na ordem correta"""
    print("\n" + "="*60)
    print("POPULANDO BANCO DE DADOS COM REGISTROS DE EXEMPLO")
    print("="*60 + "\n")
    
    try:
        # Tabelas base (sem dependências)
        populate_areas_saber()
        populate_ocupacoes()
        populate_periodos()
        populate_tipos_avaliacao()
        populate_turmas()
        populate_ufs()
        
        # Nível 1 de dependência
        populate_cidades()
        populate_instituicoes()
        populate_pessoas()
        
        # Nível 2+ de dependência
        populate_cursos()
        populate_alunos()
        populate_disciplinas()
        populate_ocorrencias()
        populate_avaliacoes()
        populate_frequencias()
        populate_matriculas()
        
        print("\n" + "="*60)
        print("[OK] BANCO DE DADOS POPULADO COM SUCESSO!")
        print("="*60 + "\n")
        
        # Resumo
        print("RESUMO DE REGISTROS CRIADOS:")
        print(f"  • Áreas do Saber: {areaSaber.objects.count()}")
        print(f"  • Ocupações: {Ocupacao.objects.count()}")
        print(f"  • Períodos: {Periodo.objects.count()}")
        print(f"  • Tipos de Avaliação: {tipoAvaliacao.objects.count()}")
        print(f"  • Turmas: {Turma.objects.count()}")
        print(f"  • UFs: {UF.objects.count()}")
        print(f"  • Cidades: {Cidade.objects.count()}")
        print(f"  • Instituições: {Instituicao.objects.count()}")
        print(f"  • Pessoas: {Pessoa.objects.count()}")
        print(f"  • Cursos: {Curso.objects.count()}")
        print(f"  • Alunos: {Aluno.objects.count()}")
        print(f"  • Disciplinas: {Disciplina.objects.count()}")
        print(f"  • Ocorrências: {Ocorrencia.objects.count()}")
        print(f"  • Avaliações: {Avaliacao.objects.count()}")
        print(f"  • Frequências: {Frequencia.objects.count()}")
        print(f"  • Matrículas: {Matricula.objects.count()}")
        print()
        
    except Exception as e:
        print(f"\n[ERRO] ERRO ao popular banco de dados: {e}")
        import traceback
        traceback.print_exc()
        sys.exit(1)

if __name__ == "__main__":
    main()

