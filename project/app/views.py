from django.shortcuts import render
from app.models import Mymovie

def movieticket(request):
    if request.method == 'POST':
        user_name = request.POST.get('name')
        movie = request.POST.get('movie')
        price = request.POST.get('price')
        pic_time = request.POST.get('time')
        confirm_time = request.POST.get('ctime')

        if Mymovie.objects.filter(name=user_name).exists():
            msg = 'Cannot book this time'
            return render(request, 'ticket_form.html', {'msg': msg})
        else:
            if pic_time == confirm_time:
                Mymovie.objects.create(movie_time=pic_time, name=user_name, movie_name=movie, movie_price=price)
                msg = 'Ticket confirmed'
            else:
                msg = 'Pick time and confirm time do not match'
            return render(request, 'ticket_form.html', {'msg': msg})
    else:
        return render(request, 'ticket_form.html')


def showticket(request):
    tck=Mymovie.objects.all()
    return render(request,'ticket_history.html',{'ticket_data':tck})
# def delete(request,pk):
#     del_data=Mymovie.objects.get(id=pk)
#     del_data.delete()
#     tck=Mymovie.objects.all()
#     return render(request,'ticket_history.html',{'ticket_data':tck})

# def edit(request,pk):
#     myupdatedata=Mymovie.objects.get(id=pk)
#     print(myupdatedata)
#     newpic=Mymovie.objects.all()
#     # print(newpic)
#     return render(request,'update.html',{'data':newpic,'data1':myupdatedata})
# def updatedata(request,pk):
#     if(request.method=="POST"):
#         x=Mymovie.objects.get(id=pk)
#         name=request.POST.get('name')       
#         movie=request.POST.get('movie')       
#         price=request.POST.get('price')       
#         time=request.POST.get('time')       
#         x.name=name
#         x.movie_name=movie
#         x.movie_price=price
#         x.movie_time=time                 
#         x.save()
#         newmovie=Mymovie.objects.all()
#         return render(request,'ticket_history.html',{'ticket_data':newmovie})