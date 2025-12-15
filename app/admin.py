from django.contrib import admin
from .models import *
    
class CursoAreaInline(admin.TabularInline):
    model = Curso
    fk_name = 'areaSaber'
    extra = 1

class DisciplinaInline(admin.TabularInline):
    model = Disciplina
    extra = 1
    
class CidadeInline(admin.TabularInline):
    model = Cidade
    extra = 1

class CursoInstituicaoInline(admin.TabularInline):
    model = Curso
    fk_name = 'instituicao'
    extra = 1

class CursoOcorrenciaInline(admin.TabularInline):
    model = Curso
    fk_name = 'ocorrencia'
    extra = 1

class AvaliacaoInline(admin.TabularInline):
    model = Avaliacao
    extra = 1
    
class InstituicaoInline(admin.TabularInline):
    model = Instituicao
    extra = 1
    
class AlunoInline(admin.TabularInline):
    model = Aluno
    extra = 1
    
class PessoaInline(admin.TabularInline):
    model = Pessoa
    extra = 1
    
class CidadeAdmin(admin.ModelAdmin):
    list_display = ('nome',)
    search_fields = ('nome',)
    inlines = [InstituicaoInline, PessoaInline]
    
class OcupacaoAdmin(admin.ModelAdmin):
    list_display = ('nome',)
    search_fields = ('nome',)
    inlines = [PessoaInline]
    
class InstituicaoAdmin(admin.ModelAdmin):
    list_display = ('nome',)
    search_fields = ('nome',)
    inlines = [CursoInstituicaoInline]

class CursoAdmin(admin.ModelAdmin):
    list_display = ('nome',)
    search_fields = ('nome',)
    inlines = [DisciplinaInline]
    
class AreaSaberAdmin(admin.ModelAdmin):
    list_display = ('nome',)
    search_fields = ('nome',)
    inlines = [CursoAreaInline]
    
class DisciplinaAdmin(admin.ModelAdmin):
    list_display =("nome",)
    search_fields = ("nome",)
    inlines = [AvaliacaoInline]
    
class TurmaAdmin(admin.ModelsAdmin):
    list_display =("nome",)
    search_fields = ("nome",)
    inlines = [AlunoInline]
    
class UFAdmin(admin.ModelAdmin):
    list_display =("nome",)
    search_fields = ("nome",)
    inlines = [CidadeInline]


admin.site.register(areaSaber, AreaSaberAdmin)
admin.site.register(Cidade, CidadeAdmin)
admin.site.register(Ocupacao, OcupacaoAdmin)
admin.site.register(Instituicao, InstituicaoAdmin)
admin.site.register(Curso, CursoAdmin)
admin.site.register(Disciplina, DisciplinaAdmin)
admin.site.register(Turma, TurmaAdmin)
admin.site.register(UF, UFAdmin)
admin.site.register(Pessoa)
admin.site.register(Aluno)
admin.site.register(Avaliacao)
