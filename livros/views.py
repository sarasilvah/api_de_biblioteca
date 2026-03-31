import json
from django.http import JsonResponse
from django.views.decorators.csrf import csrf_exempt
from .models import Livro


@csrf_exempt
def lista_livros(request):

    # GET geral - listar todos os livros
    if request.method == 'GET':
        livros = list(Livro.objects.all().values())
        return JsonResponse(livros, safe=False)

    # POST - cadastrar novo livro
    elif request.method == 'POST':
        dados = json.loads(request.body)

        livro = Livro.objects.create(
            titulo=dados['titulo'],
            autor=dados['autor'],
            genero=dados['genero'],
            descricao=dados['descricao'],
            ano_publicacao=dados['ano_publicacao'],
            status=dados['status']
        )

        return JsonResponse({
            "mensagem": "Livro cadastrado com sucesso",
            "id": livro.id
        }, status=201)


@csrf_exempt
def detalhe_livro(request, id):
    livro = Livro.objects.get(id=id)

    # GET por id
    if request.method == 'GET':
        dados = {
            "id": livro.id,
            "titulo": livro.titulo,
            "autor": livro.autor,
            "genero": livro.genero,
            "descricao": livro.descricao,
            "ano_publicacao": livro.ano_publicacao,
            "status": livro.status
        }
        return JsonResponse(dados)

    # PUT - atualizar livro
    elif request.method == 'PUT':
        dados = json.loads(request.body)

        livro.titulo = dados['titulo']
        livro.autor = dados['autor']
        livro.genero = dados['genero']
        livro.descricao = dados['descricao']
        livro.ano_publicacao = dados['ano_publicacao']
        livro.status = dados['status']
        livro.save()

        return JsonResponse({"mensagem": "Livro atualizado com sucesso"})

    # DELETE - excluir livro
    elif request.method == 'DELETE':
        livro.delete()
        return JsonResponse({"mensagem": "Livro excluído com sucesso"})


def livros_disponiveis(request):
    # GET filtrada
    if request.method == 'GET':
        livros = list(Livro.objects.filter(status='disponivel').values())
        return JsonResponse(livros, safe=False)