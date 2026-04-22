from django.http import HttpResponse
from django.shortcuts import render
from accounts.models import *

def Index(request):
   # all_banner=TblBanner.objects.all()
    data_banner=Image.objects.filter(image_type_id=1)
    data_logo=Image.objects.filter(image_type_id=2)
    data_slideshow=Image.objects.filter(image_type_id=3)
    data_leftside=Image.objects.filter(image_type_id=4)
    data_rightside=Image.objects.filter(image_type_id=5)
    data_footer=Image.objects.filter(image_type_id=6)
    
    data_menu=Menu.objects.all()

    context={
        'data_banners':data_banner,
        'data_logos':data_logo,
        'data_slideshows':data_slideshow,
        'data_leftsides':data_leftside, 
        'data_rightsides':data_rightside,
        'data_footers':data_footer,
        
        'data_menus':data_menu,
        
    }

    return render(request, 'accounts/index.html',context)



def MenuDetailFunction(request,pk):
    
    data_banner=Image.objects.filter(image_type_id=1)
    data_logo=Image.objects.filter(image_type_id=2)
    data_slideshow=Image.objects.filter(image_type_id=3)
    data_leftside=Image.objects.filter(image_type_id=4)
    data_rightside=Image.objects.filter(image_type_id=5)
    data_footer=Image.objects.filter(image_type_id=6)
    
    data_menu=Menu.objects.all()

    data_menu_detail=MenuDetail.objects.filter(menu_id=pk)

    context={
       
        
        'data_menu_details':data_menu_detail,
        'data_banners':data_banner,
        'data_logos':data_logo,
        'data_slideshows':data_slideshow,
        'data_leftsides':data_leftside,
        'data_rightsides':data_rightside,
        'data_footers':data_footer,
        'data_menus':data_menu,
        
        

    }
    return render(request, 'accounts/menuDetail.html',context)