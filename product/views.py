from django.shortcuts import render
from rest_framework.viewsets import ViewSet
from . serializers import ProductSerializer
from . models import Product
from rest_framework.response import Response
from rest_framework import status

class ProductViewSetView(ViewSet):
    def list(self, request):
        products = Product.objects.all()
        serializer = ProductSerializer(products , many=True)
        return Response(serializer.data ,status=status.HTTP_200_OK)

    def retrieve(self,request , pk =None):
        product = Product.objects.get(id=pk)
        serializer = ProductSerializer(product)
        return Response(serializer.data , status=status.HTTP_200_OK)

    def update(self,request , pk=None):
        product = Product.objects.get(id = pk)
        serializer = ProductSerializer(product ,data=request.data)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data ,status=status.HTTP_201_CREATED)
        return Response(serializer.errors ,status=status.HTTP_400_BAD_REQUEST)

    def partial_update(self,request , pk=None):
        product = Product.objects.get(id = pk)
        serializer = ProductSerializer(product ,data=request.data ,partial = True)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data ,status=status.HTTP_201_CREATED)
        return Response(serializer.errors ,status=status.HTTP_400_BAD_REQUEST)

    def destroy(self ,request ,pk =None):
        product =Product.objects.get(id = pk)
        product.delete()
        return Response({"message" : "product deleted"} ,status=status.HTTP_200_OK)