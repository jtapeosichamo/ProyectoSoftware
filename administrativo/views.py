from django.shortcuts import render
from rest_framework import viewsets
from rest_framework.decorators import action
from rest_framework.response import Response


from .models import Usuario, Favorito
from .serializers import (
    UsuarioSerializer,
    FavoritoSerializer
)


class UsuarioViewSet(viewsets.ModelViewSet):
    queryset = Usuario.objects.all()
    serializer_class = UsuarioSerializer

    @action(detail=False, methods=['post'])
    def login(self, request):
        email = request.data.get("email")
        password = request.data.get("password")

        usuario = Usuario.objects.filter(email=email, password=password).first()

        if usuario:
            return Response({
                "status": "success",
                "usuario": UsuarioSerializer(usuario).data
            })
        else:
            return Response({"status": "error", "message": "Credenciales incorrectas"}, status=400)



class FavoritoViewSet(viewsets.ModelViewSet):
    queryset = Favorito.objects.all()
    serializer_class = FavoritoSerializer

    @action(detail=False, methods=['post'])
    def agregar(self, request):
        usuario_id = request.data.get("usuario_id")
        nombre_lugar = request.data.get("nombre_lugar")
        direccion = request.data.get("direccion")
        tipo = request.data.get("tipo")
        latitud = request.data.get("latitud")
        longitud = request.data.get("longitud")
        puntuacion = request.data.get("puntuacion")
        foto_url = request.data.get("foto_url")

        if not nombre_lugar:
            return Response({"status": "error", "message": "El nombre del lugar es obligatorio"}, status=400)

        favorito, creado = Favorito.objects.get_or_create(
            usuario_id=usuario_id,
            nombre_lugar=nombre_lugar,
            defaults={
                "direccion": direccion,
                "tipo": tipo,
                "latitud": latitud,
                "longitud": longitud,
                "puntuacion": puntuacion,
                "foto_url": foto_url
            }
        )

        return Response({
            "status": "success",
            "favorito": FavoritoSerializer(favorito).data,
            "creado": creado
        })

    @action(detail=False, methods=['get'])
    def por_usuario(self, request):
        usuario_id = request.query_params.get("usuario_id")
        favoritos = Favorito.objects.filter(usuario_id=usuario_id)
        return Response(FavoritoSerializer(favoritos, many=True).data)
