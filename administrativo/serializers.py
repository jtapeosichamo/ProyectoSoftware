from rest_framework import serializers
from .models import Usuario, Favorito
class UsuarioSerializer(serializers.ModelSerializer):
    class Meta:
        model = Usuario
        fields = '__all__'

class FavoritoSerializer(serializers.ModelSerializer):
    #usuario = UsuarioSerializer(read_only=True)
    usuario_id = serializers.PrimaryKeyRelatedField(
        queryset=Usuario.objects.all(), write_only=True, source='usuario'
    )

    class Meta:
        model = Favorito
        fields = [
            'id',
            'usuario',
            'usuario_id',
            'nombre_lugar',
            'direccion',
            'tipo',
            'latitud',
            'longitud',
            'puntuacion',
            'foto_url',
            'created_at'
        ]