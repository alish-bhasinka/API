from django.shortcuts import render
from rest_framework.decorators import api_view
from rest_framework.response import Response
from .models import Stds
from .serializers import ColzStudentSerializer,LoginSerializer
from rest_framework.views import APIView
from rest_framework import viewsets

## saame lik below its  works
class PersonApi(APIView):
    def get(self,request):
        data = Stds.objects.all()
        sel = ColzStudentSerializer(data, many=True)
        return Response(sel.data)
    def post(self,request):
        return Response({'message':'this is a post request'})
    def put(self,request):
        return Response({'message':'this is a put request'})
    def patch(self,request):
        return Response({'message':'this is a patch request'})
    def delete(self,request):
        data= request.data
        obj = Person.objects.get(id=data['id'])
        obj.delete()
        return Response({'message':'student deleted'})

@api_view(['POST'])

def login(request):
    data=request.data
    serializer=LoginSerializer(data=data)
    if serializer.is_valid():
        data=serializer.validated_data
        print(data)
        
        return Response('message:sucess')
   
    return Response(serializer.errors)

    




@api_view(['GET','POST','PATCH','DELETE','PUT'])
def apinew(request):
    if request.method=='GET':
        
        data = Stds.objects.all()
        sel = ColzStudentSerializer(data, many=True)
        return Response(sel.data)
    if request.method=='POST':
        serializer = ColzStudentSerializer(data=request.data)
        if serializer.is_valid():
            serializer.save()
        return Response(serializer.errors)
    if request.method=='PUT':
        data = request.data
        serializer = ColzStudentSerializer(data=data)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data)

        return Response(serializer.errors)

    if request.method=='DELETE':
        data= request.data
        obj = Person.objects.get(id=data['id'])
        obj.delete()
        return Response({'message':'student deleted'})


        

   ##if request.method=='PATCH':
      ##  data=request.data
      ##  ob= Student.objects.get(id=data['id'])
      ##  sel = StudentSerializer(ob,data=data,partial=True)
      ##  if sel.is_valid():
        ##    sel.save()
        ##    return Response(sel.data)
        ##return Response(serializer.errors)




class PeopleModeview(viewsets.ModelViewSet):
    serializer_class=ColzStudentSerializer
    queryset = Stds.objects.all()