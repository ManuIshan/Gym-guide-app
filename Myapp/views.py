from datetime import datetime

from django.core.files.storage import FileSystemStorage
from django.http import HttpResponse, JsonResponse
from django.shortcuts import render

# Create your views here.
from Myapp.models import *


def loginget(request):
    return render(request,'loginindex.html')

def loginpost(request):
    username=request.POST['textfield']
    password=request.POST['textfield2']
    log=Login.objects.filter(username=username,password=password)
    if log.exists():
        log1 = Login.objects.get(username=username, password=password)
        request.session['lid']=log1.id
        if log1.type=="admin":
            return HttpResponse('''<script>alert('Login Successfull');window.location="/myapp/admin_home/"</script>''')
        elif log1.type=="trainer":

            return HttpResponse('''<script>alert('Login Successfull');window.location="/myapp/trainer_home/"</script>''')
        else:
            return HttpResponse('''<script>alert('User Not Found');window.location="/myapp/login/"<script>''')
    else:
        return HttpResponse('''<script>alert('User Invalid');window.location="/myapp/login/"<script>''')


def admin_addtrainerget(request):
    return render(request,'admin/addtrainer.html')

def admin_addtrainerpost(request):
    name=request.POST['textfield']
    phone=request.POST['textfield2']
    email=request.POST['textfield3']
    qualification=request.POST['textfield4']
    gender=request.POST['RadioGroup1']
    dob=request.POST['textfield5']
    photo=request.FILES['fileField']
    experience=request.POST['textfield6']
    import random
    password=random.randint(0000,9999)

    Log=Login()
    Log.username=email
    Log.password=password
    Log.type="trainer"
    Log.save()

    fs=FileSystemStorage()
    date=datetime.now().strftime("%Y%m%d%H%M%S")+".jpg"
    fn=fs.save(date,photo)
    path=fs.url(date)


    tobj=Trainer()
    tobj.LOGIN=Log
    tobj.name=name
    tobj.phone=phone
    tobj.email=email
    tobj.qualification=qualification
    tobj.gender=gender
    tobj.age=dob
    tobj.photo=path
    tobj.experience=experience
    tobj.save()

    return HttpResponse('''<script>alert('Successfull');window.location="/myapp/admin_home/"</script>''')


def admin_viewtrainerget(request):
    res=Trainer.objects.all()
    return render(request,'admin/viewtrainer.html',{"data":res})


def admin_viewtrainerpost(request):
    search=request.POST['textfield']
    res = Trainer.objects.filter(name__icontains=search)
    return render(request,'admin/viewtrainer.html',{"data": res})


def admin_edittrainerget(request,tid):
    res=Trainer.objects.get(id=tid)
    return render(request,'admin/edittrainer.html',{"data":res})


def admin_edittrainerpost(request):

    tid=request.POST['tid']
    name=request.POST['textfield']
    phone=request.POST['textfield2']
    email=request.POST['textfield3']
    qualification=request.POST['textfield4']
    gender=request.POST['RadioGroup1']
    dob=request.POST['textfield5']
    photo=request.FILES['fileField']
    experience = request.POST['textfield6']
    if 'fileField' in request.FILES:


        fs = FileSystemStorage()
        date = datetime.now().strftime("%Y%m%d%H%M%S") + ".jpg"
        fn = fs.save(date, photo)
        path = fs.url(date)

        tobj = Trainer.objects.get(id=tid)
        tobj.name = name
        tobj.phone = phone
        tobj.email = email
        tobj.qualification = qualification
        tobj.gender = gender
        tobj.age = dob
        tobj.photo = path
        tobj.experience = experience
        tobj.save()
    tobj = Trainer.objects.get(id=tid)
    tobj.name = name
    tobj.phone = phone
    tobj.email = email
    tobj.qualification = qualification
    tobj.gender = gender
    tobj.age = dob
    tobj.experience = experience
    tobj.save()

    return HttpResponse('''<script>alert('Successfull');window.location="/myapp/admin_viewtrainer/"</script>''')

def delete_trainer(request,tid):
    res=Trainer.objects.filter(id=tid).delete()
    return HttpResponse('''<script>alert('Delete Successfull');window.location="/myapp/admin_viewtrainer/"</script>''')





def admin_serviceplanget(request):
    return render(request,'admin/serviceplan.html')

def admin_serviceplanpost(request):
    plan=request.POST['select']
    amnt=request.POST['nbr']
    dur=request.POST['dur']

    sobj=Serviceplan()
    sobj.Splan=plan
    sobj.amount=amnt
    sobj.duration=dur
    sobj.save()
    return HttpResponse('''<script>alert('Successfull');window.location="/myapp/admin_home/"</script>''')



def admin_viewserviceplanget(request):
    res=Serviceplan.objects.all()
    return render(request,'admin/viewservice.html',{"data":res})

def admin_viewserviceplanpost(request):
    search=request.POST['search']
    res = Serviceplan.objects.filter(Splan__icontains=search)
    return render(request, 'admin/viewservice.html', {"data": res})



def admin_editservice(request,sid):
    res=Serviceplan.objects.get(id=sid)
    return render(request,'admin/editserviceplan.html',{"data":res})



def admin_editservicepost(request):
    plan = request.POST['select']
    sid=request.POST['sid']
    sobj = Serviceplan.objects.get(id=sid)
    sobj.Splan = plan
    sobj.save()
    return HttpResponse('''<script>alert('Successfull');window.location="/myapp/admin_viewserviceplan/"</script>''')

def delete_serviceplan(request,sid):
    res=Serviceplan.objects.filter(id=sid).delete()
    return HttpResponse('''<script>alert('Delete Successfull');window.location="/myapp/admin_viewserviceplan/"</script>''')



def admin_viewuser(request):
    res=User.objects.all()
    return render(request,'admin/viewuser.html',{"data":res})


def admin_viewuserpost(request):
    search=request.POST['textfield']
    res = User.objects.filter(name__icontains=search)
    return render(request, 'admin/viewuser.html', {"data": res})


def admin_viewworkoutplan(request):
    res=Workoutplan.objects.all()
    return render(request,'admin/viewworkoutplan.html',{"data":res})



def admin_viewworkoutplanpost(request):
    plan=request.POST['textfield']
    res = Workoutplan.objects.filter(plan__icontains=plan)
    return render(request, 'admin/viewworkoutplan.html', {"data": res})


def admin_viewcomplaintandsendreply(request):
    res=Complaint.objects.all()
    return render(request,'admin/viewcomplaintandsendreply.html',{"data":res})

def send_replay(request,id):
    res=Complaint.objects.get(id=id)
    return render(request,'admin/sendreply.html',{"data":res})

def admin_viewcomplaintandsendreply_post(request):
    fromdate=request.POST['textfield']
    todate=request.POST['textfield2']
    res = Complaint.objects.filter(date__range=[fromdate,todate])
    return render(request, 'admin/viewcomplaintandsendreply.html', {"data": res})



def admin_sendreply(request,cid):
    return render(request,'admin/sendreply.html',{"cid":cid})

def admin_sendreply_post(request):
    reply=request.POST['textarea']
    cid=request.POST['cid']

    Complaint.objects.filter(id=cid).update(reply=reply,status="replied")
    return HttpResponse(
        '''<script>alert('Sending Successfull');window.location="/myapp/admin_viewcomplaintandsendreply/"</script>''')


def admin_viewreview(request):
    res=Review.objects.all()
    return render(request,'admin/viewreviews.html',{"data":res})


def admin_viewreview_post(request):
    fromdate=request.POST['fdate']
    Todate=request.POST['tdate']
    res = Review.objects.filter(date__range=[fromdate,Todate])
    return render(request, 'admin/viewreviews.html', {"data": res})


def admin_changepassword(request):
    return render(request,'admin/changepassword.html')

def admin_changepassword_post(request):
    currentpassword=request.POST['textfield']
    newpassword=request.POST['textfield2']
    confirmpassword=request.POST['textfield3']
    res=Login.objects.filter(id=request.session['lid'],password=currentpassword)
    if res.exists():
        if newpassword==confirmpassword:
            res = Login.objects.filter(id=request.session['lid'], password=currentpassword).update(password=confirmpassword)
            return HttpResponse(
                '''<script>alert('Changed Successfully');window.location="/myapp/login/"</script>''')
        else:
            return HttpResponse(
                '''<script>alert('password mismatched');window.location="/myapp/admin_changepassword/"</script>''')
    else:
        return HttpResponse(
            '''<script>alert('Invalid');window.location="/myapp/admin_changepassword/"</script>''')


def admin_assigntrainerslot(request):
    res=Trainer.objects.all()
    return render(request,'admin/assigntrainerslot.html',{"data":res})

def admin_assigntrainerslot_post(request):
    fromtime=request.POST['textfield']
    totime=request.POST['textfield2']
    trainer=request.POST['select']
    date=request.POST['date']

    aobj=Assignslot()
    aobj.TRAINER=Trainer.objects.get(id=trainer)
    aobj.fromtime=fromtime
    aobj.totime=totime
    aobj.date=date
    aobj.save()

    return HttpResponse(
        '''<script>alert('Assigning Succesfull');window.location="/myapp/admin_home/"</script>''')


def admin_viewassign(request):
    res=Assignslot.objects.all()
    return render(request,'admin/viewassign.html',{"data":res})

def admin_viewassign_post(request):
    fromdate=request.POST['textfield']
    todate=request.POST['textfield2']
    res = Assignslot.objects.filter(date__range=[fromdate,todate])
    return render(request, 'admin/viewassign.html', {"data": res})

def admin_editassign(request,id):
    res=Assignslot.objects.get(id=id)
    aa=Trainer.objects.all()
    return render(request,'admin/editassigntrainerslot.html',{"data1":res,"data":aa})


def admin_deleteassign(request,id):
    res=Assignslot.objects.get(id=id).delete()
    return HttpResponse(
        '''<script>alert('Delete Succesfull');window.location="/myapp/admin_viewassign/#id"</script>''')



def admin_editassign_post(request):
    fromtime = request.POST['textfield']
    totime = request.POST['textfield2']
    trainer = request.POST['select']
    date = request.POST['date']
    sid=request.POST['sid']

    aobj = Assignslot.objects.get(id=sid)
    aobj.TRAINER = Trainer.objects.get(id=trainer)
    aobj.fromtime = fromtime
    aobj.totime = totime
    aobj.date = date
    aobj.save()

    return HttpResponse(
        '''<script>alert('Update Succesfull');window.location="/myapp/admin_viewassign/#id"</script>''')


def admin_uploadworkout(request):
    ser = Serviceplan.objects.all()
    tr = Trainer.objects.all()
    return render(request,'admin/uploadworkout.html',{"data":ser,"tr":tr})

def admin_uploadworkout_post(request):
    workoutname=request.POST['textfield']
    ser=request.POST['ser']
    tr=request.POST['tr']
    abt=request.POST['abt']
    photo=request.FILES['fileField']
    lid=request.session['lid']

    fs = FileSystemStorage()
    date = "workout/"+datetime.now().strftime("%Y%m%d%H%M%S") + ".mp4"
    fn = fs.save(date, photo)
    path = fs.url(date)

    obj=Workoutplan()
    obj.TRAINER_id=tr
    obj.plan=workoutname
    obj.SERVICEPLAN_id=ser
    obj.photo=path
    obj.description=abt
    obj.save()
    return HttpResponse(
        '''<script>alert('Succesfull');window.location="/myapp/admin_home/"</script>''')


def  admin_addetiquette(request):
    return render(request,'admin/addetiquite.html')


def  admin_addetiquette_post(request):
    Description=request.POST['textarea']

    obj=Etiquette()
    obj.Description=Description
    obj.save()
    return HttpResponse(
        '''<script>alert('Succesfull');window.location="/myapp/admin_viewetiquette/#id"</script>''')



def  admin_editetiquette(request,id):
    e = Etiquette.objects.get(id = id)
    return render(request,'admin/addetiquite.html',{'data':e})


def  admin_editetiquette_post(request):
    id = request.POST['id']
    Description=request.POST['textarea']

    obj=Etiquette.objects.get(id = id)
    obj.Description=Description
    obj.save()
    return HttpResponse(
        '''<script>alert('Succesfull');window.location="/myapp/admin_viewetiquette/#id"</script>''')



def admin_viewvideos(request):
    res=Workoutvideos.objects.all()
    return render(request,'admin/viewvideos.html',{"data":res})

def admin_viewvideos_post(request):
    search=request.POST['textfield']
    res = Workoutvideos.objects.filter(workoutname__icontains=search)
    return render(request, 'admin/viewvideos.html', {"data": res})


def admin_editworkout(request,id):
    res=Workoutplan.objects.get(id=id)
    ser = Serviceplan.objects.all()
    tr = Trainer.objects.all()
    return render(request,'admin/editworkoutplan.html',{"data":res,"ser":ser,"tr":tr})


def admin_deleteworkout(request,id):
    res=Workoutplan.objects.get(id=id).delete()
    return HttpResponse(
        '''<script>alert('Succesfull');window.location="/myapp/admin_viewworkoutplan/"</script>''')


def admin_editworkout_post(request):
    workoutname=request.POST['textfield']
    ser=request.POST['ser']
    tr=request.POST['tr']
    abt=request.POST['abt']
    lid=request.session['lid']
    id=request.POST['id']

    obj=Workoutplan.objects.get(id=id)

    if 'fileField' in request.FILES:
        photo = request.FILES['fileField']
        fs = FileSystemStorage()
        date = "workout/"+datetime.now().strftime("%Y%m%d%H%M%S") + ".jpg"
        fn = fs.save(date, photo)
        path = fs.url(date)
        obj.photo = path
        obj.save()

    obj.TRAINER_id=tr
    obj.plan=workoutname
    obj.SERVICEPLAN_id=ser
    obj.description=abt
    obj.save()
    return HttpResponse(
        '''<script>alert('Succesfull');window.location="/myapp/admin_viewworkoutplan/"</script>''')

def delete_videos(request,id):
    res=Workoutvideos.objects.filter(id=id).delete()
    return HttpResponse(
        '''<script>alert('Delete Succesfull');window.location="/myapp/admin_viewvideos/"</script>''')


def admin_viewetiquette(request):
    res=Etiquette.objects.all()
    return render(request,'admin/viewetiquite.html',{"data":res})


def admin_viewetiquette_post(request):
    return render(request,'admin/viewetiquite.html')

def delete_etiquette(request,id):
    res=Etiquette.objects.get(id=id).delete()
    return HttpResponse(
        '''<script>alert('Delete Succesfull');window.location="/myapp/admin_viewetiquette/"</script>''')


def admin_home(request):
    return render(request,'admin/homeindex.html')



#######################################################################
#################################trainer #############################

def trainer_home(request):
    return render(request,'trainer/homeindex.html')

def trainer_viewprofile(request):
    res=Trainer.objects.get(LOGIN_id=request.session['lid'])
    return render(request,"trainer/viewprofile.html",{"data":res})

def trainer_view_serviceplan(request):
    res=Serviceplan.objects.all()
    return render(request,"trainer/viewserviceplan.html",{"data":res})

def trainer_view_serviceplan_post(request):
   search=request.POST['search']
   res = Serviceplan.objects.filter(Splan__icontains=search)
   return render(request, "trainer/viewserviceplan.html", {"data": res})


def trainer_manage_workoutplan(request):
    res=Serviceplan.objects.all()
    return render(request,"trainer/manageworkoutplan.html",{"data":res})





def trainer_manage_workoutplan_post(request):
    Serviceplan=request.POST['select']
    Plan=request.POST['textfield']
    photo=request.FILES['filefield']
    description=request.POST['textarea']

    fs = FileSystemStorage()
    date = "workoutplan/"+datetime.now().strftime("%Y%m%d%H%M%S") + ".mp4"
    fn = fs.save(date,photo)
    path = fs.url(date)

    wobj=Workoutplan()
    wobj.plan=Plan
    wobj.SERVICEPLAN_id=Serviceplan
    wobj.photo=path
    wobj.description=description
    wobj.TRAINER=Trainer.objects.get(LOGIN=request.session['lid'])
    wobj.save()

    return HttpResponse(
        '''<script>alert('CREATED Succesfull');window.location="/myapp/trainer_home/"</script>''')

def trainer_view_workoutplan(request):
    res=Workoutplan.objects.filter(TRAINER__LOGIN__id=request.session['lid'])
    return render(request,"trainer/viewtrainerworkout.html",{"data":res})

def trainer_view_workoutplan_POST(request):
    SEARCH=request.POST['textfield']
    res=Workoutplan.objects.filter(plan__icontains=SEARCH,TRAINER__LOGIN__id=request.session['lid'])
    return render(request,"trainer/viewtrainerworkout.html",{"data":res})


def delete_workoutplan(request,id):
    res=Workoutplan.objects.filter(id=id).delete()
    return HttpResponse('''<script>alert('Delete Successfull');window.location="/myapp/trainer_view_workoutplan/"</script>''')



def trainer_editworkoutplan(request,id):
    res=Workoutplan.objects.get(id=id)
    res1 = Serviceplan.objects.all()
    return render(request,"trainer/editworkoutplan.html",{"data":res,"data1":res1})

def trainer_edit_post(request):
    Serviceplan=request.POST['select']
    Plan=request.POST['textfield']
    description=request.POST['textarea']
    wid=request.POST['wid']

    if 'filefield' in request.FILES:

        photo = request.FILES['filefield']
        fs = FileSystemStorage()
        date = "workoutplan/"+datetime.now().strftime("%Y%m%d%H%M%S") + ".mp4"
        fn = fs.save(date,photo)
        path = fs.url(date)

        wobj=Workoutplan.objects.get(id=wid)

        wobj.plan=Plan
        wobj.SERVICEPLAN_id=Serviceplan
        wobj.photo=path
        wobj.description=description
        wobj.TRAINER=Trainer.objects.get(LOGIN=request.session['lid'])
        wobj.save()

    wobj = Workoutplan.objects.get(id=wid)
    wobj.plan = Plan
    wobj.SERVICEPLAN_id = Serviceplan
    wobj.description = description
    wobj.TRAINER = Trainer.objects.get(LOGIN=request.session['lid'])
    wobj.save()
    return HttpResponse(
        '''<script>alert('Updated Succesfull');window.location="/myapp/trainer_view_workoutplan/"</script>''')



def trainer_manage_dietplan(request):
    a=Serviceplan.objects.all()
    return render(request,"trainer/managedietplan.html",{"data":a})


def trainer_manage_dietplan_post(request):

     serviceplan=request.POST['select']
     Days=request.POST['select1']
     Session=request.POST['textfield']
     Diets=request.POST['textfield2']
     lid = request.session['lid']

     dobj=Dietplan()
     dobj.Days=Days
     dobj.Session=Session
     dobj.diets=Diets
     dobj.SERVICEPLAN_id=serviceplan
     dobj.TRAINER = Trainer.objects.get(LOGIN_id=lid)
     dobj.save()

     return HttpResponse(
         '''<script>alert('Added Succesfull');window.location="/myapp/trainer_view_workoutplan/"</script>''')


def trainer_editdietplan(request,id):
    res = Dietplan.objects.get(id=id)
    a=Serviceplan.objects.all()

    return render(request, "trainer/editdietplan.html",{"data":res,"data1":a})

def trainer_editdietplan_post(request):
    Serviceplan=request.POST['select']
    Days=request.POST['select1']
    Session=request.POST['textfield']
    Diets=request.POST['textfield2']
    id=request.POST['id']
    lid=request.session['lid']

    dobj = Dietplan.objects.get(id=id)
    dobj.Days = Days
    dobj.Session = Session
    dobj.diets = Diets
    dobj.SERVICEPLAN_id=Serviceplan
    dobj.TRAINER = Trainer.objects.get(LOGIN_id=lid)
    dobj.save()

    return HttpResponse(
        '''<script>alert('Update Succesfull');window.location="/myapp/trainer_view_workoutplan/"</script>''')


def trainer_viewdietplan(request):
    lid=request.session['lid']
    res=Dietplan.objects.filter(TRAINER__LOGIN_id=lid)
    return render(request, "trainer/viewdietplan.html",{"data":res})



def delete_dietplan(request,id):
    res=Dietplan.objects.get(id=id).delete()
    return HttpResponse('''<script>alert('Delete Successfull');window.location="/myapp/trainer_view_workoutplan/"</script>''')




def trainer_manage_tips(request):
     return render(request, "trainer/managetips.html")

def trainer_manage_tips_post(request):
    Tip=request.POST['textfield']
    tobj=Tips()
    tobj.tips=Tip
    tobj.TRAINER=Trainer.objects.get(LOGIN__id=request.session['lid'])
    tobj.save()
    return HttpResponse(
        '''<script>alert('added Successfull');window.location="/myapp/trainer_home/"</script>''')

def trainer_viewtips(request):
    res = Tips.objects.filter(TRAINER__LOGIN__id=request.session['lid'])
    print(res)
    return render(request,"trainer/viewtips.html",{"data":res})


def trainer_viewtips_post(request):
    search = request.POST['search']
    res = Tips.objects.filter(TRAINER__LOGIN__id=request.session['lid'],tips__icontains=search)
    print(res)
    return render(request,"trainer/viewtips.html",{"data":res})



def trainer_edittips(request,id):
    res=Tips.objects.get(id=id)
    return render(request,"trainer/edittips.html",{"data":res})



def trainer_edittips_post(request):
    Tip=request.POST['textfield']
    tid=request.POST['tid']
    tobj=Tips.objects.get(id=tid)
    tobj.tips = Tip
    tobj.TRAINER = Trainer.objects.get(LOGIN__id=request.session['lid'])
    tobj.save()
    return HttpResponse('''<script>alert('Edited Successfull');window.location="/myapp/trainer_viewtips/"</script>''')

def delete_tips(request,id):
    res=Tips.objects.filter(id=id).delete()
    return HttpResponse('''<script>alert('Delete Successfull');window.location="/myapp/trainer_viewtips/"</script>''')



def trainer_viewrequestorapproverequest(request):
    res=Request.objects.filter(TRAINER__LOGIN__id=request.session['lid'],status="pending")
    return render(request, "trainer/viewrequestorapproverequest.html",{"data":res})


def approve_userrequest(request,id):
    Request.objects.filter(id=id).update(status="approved")
    return HttpResponse('''<script>alert('Approved Successfull');window.location="/myapp/trainer_home/"</script>''')

def reject_userrequest(request,id):
    Request.objects.filter(id=id).update(status="rejected")
    return HttpResponse('''<script>alert('rejected Successfull');window.location="/myapp/trainer_home/"</script>''')



def trainer_viewrequestorapproverequest_post(request):
    From=request.POST['textfield2']
    To=request.POST['button']

    res = Request.objects.filter(TRAINER__LOGIN__id=request.session['lid'], status="pending",date__range=[From,To])
    return render(request, "trainer/viewrequestorapproverequest.html", {"data": res})


def trainer_viewapprovedrequest(request):
    res=Request.objects.filter(TRAINER__LOGIN__id=request.session['lid'],status="approved")
    return render(request, "trainer/viewapprovedreq.html",{"data":res})

def trainer_viewapprovedrequest_post(request):
    From = request.POST['textfield']
    to = request.POST['textfield2']
    res = Request.objects.filter(TRAINER__LOGIN__id=request.session['lid'], status="approved",date__range=[From,to])
    return render(request, "trainer/viewapprovedreq.html", {"data": res})


def trainer_viewrejectedreq(request):
    res=Request.objects.filter(TRAINER__LOGIN__id=request.session['lid'],status="rejected")
    return render(request, "trainer/viewrejectedreq.html",{"data":res})

def trainer_viewrejectedreq_post(request):
    From = request.POST['textfield']
    to = request.POST['textfield2']
    res = Request.objects.filter(TRAINER__LOGIN__id=request.session['lid'], status="rejected",date__range=[From,to])
    return render(request, "trainer/viewrejectedreq.html", {"data": res})


def trainer_changepassword(request):
    return render(request, "trainer/changepassword.html")

def trainer_changepassword_post(request):
    currentpassword=request.POST['textfield']
    newpassword=request.POST['textfield2']
    confirmpassword=request.POST['textfield3']
    res=Login.objects.filter(id=request.session['lid'],password=currentpassword)
    if res.exists():
        if newpassword==confirmpassword:
            res = Login.objects.filter(id=request.session['lid'], password=currentpassword).update(password=confirmpassword)
            return HttpResponse(
                '''<script>alert('Changed Successfully');window.location="/myapp/login/"</script>''')
        else:
            return HttpResponse(
                '''<script>alert('password mismatched');window.location="/myapp/trainer_changepassword/"</script>''')
    else:
        return HttpResponse(
            '''<script>alert('Invalid');window.location="/myapp/trainer_changepassword/"</script>''')

def trainer_chat(request, id):
    request.session["userid"] = id
    cid = str(request.session["userid"])

    qry = User.objects.get(LOGIN_id=cid)
    return render(request, "trainer/chat.html", {'photo': qry.photo, 'name': qry.name, 'toid': cid})

def trainer_chat_send(request, msg):
    FROM_id = request.session['lid']
    TOID_id = request.session['userid']

    c = Chat()
    c.FROM_id = FROM_id
    c.TO_id = TOID_id
    c.message = msg
    c.date = datetime.now().date()
    c.save()
    return JsonResponse({'status': "ok"})

def trainer_chat_view(request):
    from_id = request.session['lid']
    to_id = request.session['userid']
    l = []

    data1 = Chat.objects.filter(FROM_id=from_id, TO_id=to_id).order_by('id')
    data2 = Chat.objects.filter(FROM_id=to_id, TO_id=from_id).order_by('id')

    data = data1 | data2
    print(data)

    for res in data:
        l.append({'id': res.id, 'from': res.FROM.id, 'to': res.TO.id, 'message': res.message, 'date': res.date})

    u = User.objects.get(LOGIN_id=to_id)

    return JsonResponse({'status': "ok", 'data': l, "name": u.name, "photo": u.photo, "toid": to_id})

def trainer_delete_tip(request,id):
    Tips.objects.get(id=id).delete()
    return HttpResponse('''<script>alert('Deleted');window.location='/myapp/trainer_view_tip/#book'</script>''')


def trainer_add_session(request):
    return render(request,'trainer/add session.html')

def trainer_add_session_post(request):
    s = request.POST['ses']

    v = request.FILES['vid']
    fs = FileSystemStorage()
    date = datetime.now().strftime("%Y%m%d-%H%M%S") + ".mp4"
    fs.save(date, v)

    path = fs.url(date)
    a = request.POST['abt']
    l = request.session['lid']

    d = Session()
    d.about = a
    d.session = s
    d.TRAINER = Trainer.objects.get(LOGIN_id=l)
    d.video = path
    d.save()
    return HttpResponse('''<script>alert('Added');window.location='/myapp/trainer_view_session/#book'</script>''')


def trainer_view_session(request):
    d = Session.objects.filter(TRAINER__LOGIN_id=request.session['lid'])
    return render(request,'trainer/view session.html',{"data":d})


def trainer_search_session(request):
    srch = request.POST['search']
    d = Session.objects.filter(session__icontains=srch)
    return render(request, 'trainer/view session.html', {"data": d})


def trainer_edit_session(request,id):
    d = Session.objects.get(id=id)
    return render(request,'trainer/edit session.html',{"data":d})

def trainer_edit_session_post(request):
    s = request.POST['ses']
    a = request.POST['abt']
    l = request.session['lid']
    id = request.POST['id']

    d = Session.objects.get(id=id)
    if 'vid' in request.FILES:
        v = request.FILES['vid']
        fs = FileSystemStorage()
        date = datetime.now().strftime("%Y%m%d-%H%M%S") + ".mp3"
        fs.save(date, v)
        path = fs.url(date)
        d.video = path
        d.save()

    d.sessoin = s
    d.about = a
    d.save()
    return HttpResponse('''<script>alert('Edited');window.location='/myapp/trainer_view_session/#book'</script>''')


def trainer_delete_session(request,id):
    Session.objects.get(id=id).delete()
    return HttpResponse('''<script>alert('Deleted');window.location='/myapp/trainer_view_session/#book'</script>''')



def trainer_viewtrack(request):
    res = Progress.objects.all()
    print(res)
    return render(request,"trainer/view progress.html",{"data":res})


def trainer_viewtrack_post(request):
    fd = request.POST['fd']
    td = request.POST['td']
    res = Progress.objects.filter(date__range=[fd,td])
    print(res)
    return render(request,"trainer/view progress.html",{"data":res})






###################################################

def login(request):
    name=request.POST['name']
    password=request.POST['password']
    l=Login.objects.filter(username=name,password=password)
    if l.exists():
        log=Login.objects.get(username=name,password=password)
        lid=log.id
        if log.type=="user":
            i = User.objects.get(LOGIN_id = lid)
            return JsonResponse({'status':'ok',"lid":str(lid),"name":i.name,"photo":i.photo})
        else:
            return JsonResponse({'status':'no'})
    else:
        return JsonResponse({'status': 'no'})


def viewprofile(request):
    id=request.POST['lid']
    v=User.objects.get(LOGIN_id=id)

    return JsonResponse({'status':'ok','name':v.name,'email':v.email,
                         'phoneno':v.phoneno,'place':v.place,'pin':v.pin,'post':v.post,
                         'district':v.district,'photo':v.photo,'gender':v.gender})

def editprofile(request):
    name = request.POST['name']
    place = request.POST['place']
    email = request.POST['email']
    phoneno = request.POST['phoneno']
    post= request.POST['post']
    pin= request.POST['pin']
    district= request.POST['district']
    photo= request.POST['photo']
    gender= request.POST['gender']
    lid=request.POST['lid']


    if len(photo)>0:

        import base64
        date = datetime.now().strftime("%Y%m%d%H%M%S") + ".jpg"
        abc = base64.b64decode(photo)
        fs = open("C:\\Users\\Lenovo\\PycharmProjects\\gymguide\\media\\user\\" + date, "wb")
        photopath = '/media/user/' + date
        fs.write(abc)
        fs.close()

        uobj = User.objects.get(LOGIN__id=lid)
        uobj.name = name
        uobj.email = email
        uobj.phoneno = phoneno
        uobj.place = place
        uobj.post = post
        uobj.pin = pin
        uobj.disrict = district
        uobj.photo = photopath
        uobj.gender = gender
        uobj.save()

    uobj = User.objects.get(LOGIN__id=lid)
    uobj.name = name
    uobj.email = email
    uobj.phoneno = phoneno
    uobj.place = place
    uobj.post = post
    uobj.pin = pin
    uobj.disrict = district
    uobj.gender = gender
    uobj.save()
    return JsonResponse({'status':'ok'})


def signup(request):
    name = request.POST['name']
    place = request.POST['place']
    email = request.POST['email']
    phoneno = request.POST['phoneno']
    post= request.POST['post']
    pin= request.POST['pin']
    district= request.POST['district']
    print(district)
    photo= request.POST['photo']
    gender= request.POST['gender']
    password= request.POST['password']
    confirm_password= request.POST['confirmpassword']

    import base64
    date=datetime.now().strftime("%Y%m%d%H%M%S")+".jpg"
    abc=base64.b64decode(photo)
    fs=open("C:\\Users\\Lenovo\\PycharmProjects\\gymguide\\media\\user\\"+date,"wb")
    photopath='/media/user/'+date
    fs.write(abc)
    fs.close()



    lobj=Login()
    lobj.username=email
    lobj.password=confirm_password
    lobj.type="user"
    lobj.save()


    uobj=User()
    uobj.name=name
    uobj.email=email
    uobj.phoneno=phoneno
    uobj.place=place
    uobj.post=post
    uobj.pin=pin
    uobj.district=district
    uobj.photo=photopath
    uobj.gender=gender
    uobj.LOGIN=lobj
    uobj.save()
    return JsonResponse({'status':'ok'})

def viewtrainers(request):
    res=Trainer.objects.all()
    l=[]
    for i in res:
        l.append({"id":i.id,"name":i.name,"phone":i.phone,
                  "email":i.email,"qualification":i.qualification,"gender":i.gender,
                  "age":i.age,"photo":i.photo,"experience":i.experience})
    return JsonResponse({'status':'ok',"data":l})



def user_view_req_status(request):
    lid = request.POST['lid']
    print(lid)
    p = Request.objects.filter(USER__LOGIN_id=lid)
    l=[]
    for i in p:
        l.append({"id":i.id,
                  "name":i.TRAINER.name,
                  "phone":i.TRAINER.phone,
                  "mail":i.TRAINER.email,
                  "tid":i.TRAINER.LOGIN.id,
                  "date":i.date,
                  "status":i.status,
                  "photo":i.TRAINER.photo
                  })
    return JsonResponse({"status":"ok","data":l})




def user_chat_send(request):
    msg=request.POST['msg']
    FROM_id=request.POST['lid']
    TOID_id=request.POST['tid']
    print(TOID_id,'--toid--',FROM_id,'--fid--')


    c=Chat()
    c.FROM_id=FROM_id
    c.TO_id=TOID_id
    c.message=msg
    c.date=datetime.now().date()
    # c.time=datetime.now().time()
    c.save()
    return JsonResponse({'status':"ok"})

def user_chat_view(request):
    from_id=request.POST['lid']
    to_id=request.POST['tid']
    print(to_id,'-----------hiiii')
    l=[]

    data1=Chat.objects.filter(FROM_id=from_id,TO_id=to_id).order_by('id')
    data2=Chat.objects.filter(FROM_id=to_id,TO_id=from_id).order_by('id')

    data= data1 | data2
    print(data)

    for res in data:
        l.append({'id':res.id,
                  'from':res.FROM.id,
                  'to':res.TO.id,
                  'msg':res.message,
                 })

    u=Trainer.objects.get(LOGIN=to_id)
    print(to_id,'-----to')

    return JsonResponse({'status':"ok",
                         'data':l,
                         "name":u.name,
                         "photo":u.photo,
                         "toid":to_id})




def sendcomplaint(request):

    lid = request.POST['lid']
    comp = request.POST['about']

    om = Complaint()
    d = datetime.now().today()
    om.date = d
    om.status = 'pending'
    om.reply = 'pending'
    om.USER = User.objects.get(LOGIN_id=lid)
    om.complaint = comp
    om.save()

    return JsonResponse({'status':'ok'})


def sendreview(request):

    lid = request.POST['lid']
    review = request.POST['about']

    om = Review()
    d = datetime.now().today()
    om.date = d
    om.USER = User.objects.get(LOGIN_id=lid)
    om.review = review
    om.save()

    return JsonResponse({'status':'ok'})




def viewreply(request):
    lid = request.POST['lid']
    res=Complaint.objects.filter(USER__LOGIN_id = lid)
    l=[]
    for i in res:
        l.append({"id":i.id,
                  "date":i.date,
                  'status':i.status,
                  "complaint":i.complaint,
                  "reply":i.reply,
                  })
        print(l)
    return JsonResponse({'status':'ok',"data":l})

def sendtrainerrequest(request):

    lid = request.POST['lid']
    tid = request.POST['tid']

    om = Request()
    d = datetime.now().today()
    om.date = d
    om.status = 'pending'
    om.USER = User.objects.get(LOGIN_id=lid)
    om.TRAINER_id = tid
    om.save()

    return JsonResponse({'status':'ok'})

def viewserviceplan(request):
    res=Serviceplan.objects.all()
    l=[]
    for i in res:
        l.append({"id":i.id,
                  "plan":i.Splan,
                  "dur":i.duration,
                  "amnt":i.amount
                  })
        print(l)
    return JsonResponse({'status':'ok',"data":l})

def viewworkoutplan(request):
    sid = request.POST['sid']
    res=Workoutplan.objects.filter(SERVICEPLAN=sid)
    l=[]
    for i in res:
        l.append({"id":i.id,
                  "plan":i.plan,
                  "photo":i.photo,
                  "description":i.description})
    print(l)
    return JsonResponse({'status':'ok',"data":l})

def viewdietplan(request):
    wid = request.POST['wid']
    res =Dietplan.objects.filter(SERVICEPLAN_id=wid)
    l = []
    for i in res:
        l.append({"day":i.Days,"session":i.Session,"diets":i.diets})
    return JsonResponse({'status':'ok',"data":l})

def viewtips(request):
    res =Tips.objects.all()
    l = []
    for i in res:
        l.append({"id":i.id,
                  "tips":i.tips,
                  "trainer":i.TRAINER.name,
                  })
    return JsonResponse({'status':'ok',"data":l})

# def chatwithuser(request):
#     res = Chat.objects.all()
#     l = []
#     for i in res:
#         l.append({"frontid":i.frontid,"toid":i.toid,"message":i.message,"date":i.date})
#
#     return JsonResponse({'status':'ok',"data":l})

# def viewmotivationalvideos(request):
#
#     res =Motivationalvideo.objects.all()
#     l = []
#     for i in res:
#         l.append({"id":i.id,
#                   "title":i.title,
#                   "vid":i.video,
#                   "trainer":i.TRAINER.name,
#                   "about":i.description,
#                   })
#
#     return JsonResponse({'status':'ok',"data":l})

def viewworkoutvideo(request):
    res = Workoutvideos.objects.all()
    l = []
    for i in res:
        l.append({"video":i.video,"title":i.workoutname})
    return JsonResponse({'status':'ok',"data":l})

def tracktheirprogress(request):
    abt = request.POST['about']
    lid = request.POST['lid']

    res = Progress()
    res.description = abt
    res.date = datetime.now().today()
    res.USER = User.objects.get(LOGIN_id = lid)
    res.save()

    return JsonResponse({'status':'ok'})


def user_change_pass(request):
    old = request.POST['op']
    print(old)
    new = request.POST['np']
    print(new)
    cnew = request.POST['cp']
    print(cnew)
    id = request.POST['lid']
    print(id,'---------------------------')

    l = Login.objects.get(id=id)
    if l.password == old:
        print(l.password)
        if new == cnew:
            Login.objects.filter(id=id).update(password=cnew)
            return JsonResponse({"status":"ok"})
        else:
            return JsonResponse({"status":"no"})
    else:
        return JsonResponse({"status":"no"})


def user_view_session(request):
    p = Session.objects.all()
    l = []
    for i in p:
        l.append({"id": i.id,
                  "sess": i.session,
                  "vid": i.video,
                  "about": i.about,
                  "name": i.TRAINER.name,
                  "photo": i.TRAINER.photo})
    return JsonResponse({"status": "ok", "data": l})


