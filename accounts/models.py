from django.db import models
from ckeditor_uploader.fields import RichTextUploadingField


# Create your models here.
class TblBanner(models.Model):
    banner_name = models.CharField(max_length=200,null=True)
    banner_image = models.ImageField(upload_to='images/',null=True,blank=True)
    banner_date=models.DateTimeField(auto_now_add=True, null=True)
    
    
class ImageType(models.Model):
    image_type_name=models.CharField(max_length=200,null=True)
    image_type_date=models.DateTimeField(auto_now=True,null=True)
    
    def __str__(self):
        return f'{self.id} {self.image_type_name}'
    
class Image(models.Model):
    image_name=models.CharField(max_length=200,null=True)
    image_url=models.ImageField(upload_to='images/',
                                null=True,blank=True)
    image_link=models.CharField(max_length=200,null=True)
    image_type_id=models.ForeignKey(ImageType,
                                    on_delete=models.CASCADE,null=True)
    active=models.CharField(max_length=200,null=True)
    image_date=models.DateTimeField(auto_now_add=True,null=True)
    
    def __str__(self):
        return f'{self.image_name}'
    
class Menu(models.Model):
    menu_name_kh=models.CharField(max_length=200,null=True)
    menu_name_eng=models.CharField(max_length=200,null=True)
    order_by=models.IntegerField(blank=True,null=True)
    create_date=models.DateTimeField(auto_now_add=True,null=True)
    
    def __str__(self):
        return f'{self.id} | {self.menu_name_kh}| {self.menu_name_eng}'
    
class MenuDetail(models.Model):
    menu_id=models.ForeignKey(Menu,on_delete=models.CASCADE,null=True)
    description=RichTextUploadingField(null=True)
    menu_detail_date=models.DateTimeField(auto_now_add=True,null=True)
    
    def __str__(self):
        return self.menu_id.menu_name_eng
   
   
   

class Category(models.Model):
    category_name = models.CharField(max_length=200, null=True)
    category_image = models.ImageField(upload_to='images/Categories/',null=True,blank=True)
    def __str__(self):        
        return self.category_name
    
class Product(models.Model):
    product_name = models.CharField(max_length=200, null=True)
    category_id= models.ForeignKey(Category, on_delete=models.CASCADE, null=True)
    price = models.CharField(max_length=200, null=True)
    product_description =  RichTextUploadingField(null=True)
    weight = models.CharField(max_length=200, null=True)
    availability = models.CharField(max_length=200, null=True)
    shipping = models.CharField(max_length=200, null=True)
    product_image = models.ImageField(upload_to='images/Products/',null=True,blank=True)
    product_date = models.DateTimeField(auto_now_add=True, null=True)
    def __str__(self):        
        return self.product_name
    
class ProductDetail(models.Model):
    product_detail_name = models.CharField(max_length=200, null=True)
    product_id = models.ForeignKey(Product, on_delete=models.CASCADE, null=True)
    description =  RichTextUploadingField(null=True)
    information = RichTextUploadingField(null=True)
    reviews = RichTextUploadingField(null=True)
    product_detail_date = models.DateTimeField (auto_now_add=True, null=True)
       
    def __str__(self):        
        return self.product_detail_name
    
class ProductDetailImage(models.Model):
    product_detail_image_name = models.CharField(max_length=200, null=True)
    product_id = models.ForeignKey(Product, on_delete=models.CASCADE, null=True)
    product_detail_image = models.ImageField(upload_to='images/productDetail/',null=True,blank=True)
    image_date = models.DateTimeField(auto_now_add=True, null=True)
    def __str__(self):        
        return self.product_detail_image_name