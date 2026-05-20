from django.contrib import admin
from django.contrib.auth.admin import UserAdmin as BaseUserAdmin
from django.contrib.auth.models import User
from .models import *


class PerfilInline(admin.StackedInline):
    model = Perfil
    can_delete = False
    verbose_name_plural = 'Perfil'


class UserAdmin(BaseUserAdmin):
    inlines = (PerfilInline,)


admin.site.unregister(User)
admin.site.register(User, UserAdmin)


class CursoInline(admin.TabularInline):
    model = Curso
    extra = 1

class DisciplinaInline(admin.TabularInline):
    model = Disciplina
    extra = 1
    
class CidadeInline(admin.TabularInline):
    model = Cidade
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
    inlines = [CursoInline]

class CursoAdmin(admin.ModelAdmin):
    list_display = ('nome',)
    search_fields = ('nome',)
    inlines = [DisciplinaInline]
    
class AreaSaberAdmin(admin.ModelAdmin):
    list_display = ('nome',)
    search_fields = ('nome',)
    inlines = [CursoInline]
    
class DisciplinaAdmin(admin.ModelAdmin):
    list_display =("nome",)
    search_fields = ("nome",)
    inlines = [AvaliacaoInline]
    
class TurmaAdmin(admin.ModelAdmin):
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
admin.site.register(Perfil)
