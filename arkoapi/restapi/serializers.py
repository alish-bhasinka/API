from rest_framework import serializers
from .models import Stds
from .models import Color



class LoginSerializer(serializers.Serializer):
    email=serializers.EmailField()
    password= serializers.CharField()
    
    
    

class ColorSerializer(serializers.ModelSerializer):
    class Meta:
        model=Color
        fields=['id','color_name']

class ColzStudentSerializer(serializers.ModelSerializer):
    bgcolor=ColorSerializer()
    country = serializers.SerializerMethodField()
    class Meta:
        model = Stds
        fields = '__all__'
   
   #simple way of serializermethodfield,we can grave other table data also if need
    def get_country(self,obj):
        color_obj=Color.objects.get(id=obj.bgcolor.id)
        return{'color_name':color_obj.color_name,'hex_code':'#005'}
    
    def validate(self,data):
        special_characters = '!@#$%^&*()-+=_,<>/\;'
        if any(c in special_characters for c in data['name']):
            raise serializers.ValidationError({'name cannot cotain special chars'})
    
        
        if data['age'] < 18:
            raise serializers.ValidationError({'age': 'Age must be at least 18.'})
        return data
    def create(self, validated_data):
        bgcolor_data = validated_data.pop('bgcolor')
        bgcolor = Color.objects.create(**bgcolor_data)
        student = Stds.objects.create(bgcolor=bgcolor, **validated_data)
        return student
