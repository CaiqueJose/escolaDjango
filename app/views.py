from django.shortcuts import render, redirect, get_object_or_404
from .models import *
from django.views import View
from django.contrib import messages


def get_user_tipo(request):
    if request.user.is_authenticated and hasattr(request.user, 'perfil'):
        return request.user.perfil.tipo
    return 'comum'


def base_context(request):
    return {
        'user_tipo': get_user_tipo(request),
        'pode_filtrar_curso': get_user_tipo(request) == 'admin',
    }


class IndexView(View):
    def get(self, request, *args, **kwargs):
        cursos = Curso.objects.all()
        areas = areaSaber.objects.all()
        instituicoes = Instituicao.objects.all()
        ctx = base_context(request)
        ctx.update({
            "cursos": cursos,
            "areas": areas,
            "instituicoes": instituicoes,
        })
        return render(request, "index.html", ctx)


class PessoasView(View):
    def get(self, request, *args, **kwargs):
        pessoas = Pessoa.objects.all()
        cursos = Curso.objects.all()
        ctx = base_context(request)
        ctx.update({"pessoas": pessoas, "cursos": cursos})
        return render(request, "pessoas.html", ctx)


class CursosView(View):
    def get(self, request, *args, **kwargs):
        cursos = Curso.objects.all()
        ctx = base_context(request)
        ctx.update({"cursos": cursos})
        return render(request, "cursos.html", ctx)


class InstituicoesView(View):
    def get(self, request, *args, **kwargs):
        instituicoes = Instituicao.objects.all()
        ctx = base_context(request)
        ctx.update({"instituicoes": instituicoes})
        return render(request, "instituicoes.html", ctx)


class AreasView(View):
    def get(self, request, *args, **kwargs):
        areas = areaSaber.objects.all()
        ctx = base_context(request)
        ctx.update({"areas": areas})
        return render(request, "areas.html", ctx)


class DisciplinasView(View):
    def get(self, request, *args, **kwargs):
        disciplinas = Disciplina.objects.all()
        cursos = Curso.objects.all()
        curso_id = request.GET.get('curso')
        ctx = base_context(request)
        if ctx['pode_filtrar_curso'] and curso_id:
            disciplinas = disciplinas.filter(curso_id=curso_id)
        ctx.update({"disciplinas": disciplinas, "cursos": cursos})
        return render(request, "disciplinas.html", ctx)


class MatriculasView(View):
    def get(self, request, *args, **kwargs):
        matriculas = Matricula.objects.all()
        cursos = Curso.objects.all()
        curso_id = request.GET.get('curso')
        ctx = base_context(request)
        if ctx['pode_filtrar_curso'] and curso_id:
            matriculas = matriculas.filter(curso_id=curso_id)
        ctx.update({"matriculas": matriculas, "cursos": cursos})
        return render(request, "matriculas.html", ctx)


class FrequenciasView(View):
    def get(self, request, *args, **kwargs):
        frequencias = Frequencia.objects.all()
        cursos = Curso.objects.all()
        curso_id = request.GET.get('curso')
        ctx = base_context(request)
        if ctx['pode_filtrar_curso'] and curso_id:
            frequencias = frequencias.filter(curso_id=curso_id)
        ctx.update({"frequencias": frequencias, "cursos": cursos})
        return render(request, "frequencias.html", ctx)


class OcorrenciasView(View):
    def get(self, request, *args, **kwargs):
        ocorrencias = Ocorrencia.objects.all()
        cursos = Curso.objects.all()
        curso_id = request.GET.get('curso')
        ctx = base_context(request)
        if ctx['pode_filtrar_curso'] and curso_id:
            ocorrencias = ocorrencias.filter(curso_id=curso_id)
        ctx.update({"ocorrencias": ocorrencias, "cursos": cursos})
        return render(request, "ocorrencias.html", ctx)


class DeleteCursoView(View):
    def get(self, request, id, *args, **kwargs):
        curso = Curso.objects.get(id=id)
        curso.delete()
        messages.success(request, 'Curso excluído com sucesso!')
        return redirect(request.META.get('HTTP_REFERER', 'index'))
