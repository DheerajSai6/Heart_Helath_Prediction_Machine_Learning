from django.shortcuts import render,redirect
from appuser.models import *
from appadmin.models import uploaddata
from django.contrib import messages
import pandas as pd
import warnings
#KNN,SVM,RF,DT 
from sklearn.neighbors import KNeighborsClassifier
from sklearn.tree import DecisionTreeClassifier  
from sklearn.ensemble import RandomForestClassifier  
from  sklearn.svm import SVC
from sklearn.linear_model import LogisticRegression
from sklearn.ensemble  import GradientBoostingClassifier
from sklearn.metrics import accuracy_score,f1_score, recall_score, precision_score, auc, roc_auc_score, roc_curve
from sklearn.ensemble  import AdaBoostClassifier
# from  xgboost import XGBClassifier

from sklearn.naive_bayes import BernoulliNB
from sklearn.multiclass import OneVsRestClassifier

import time
from sklearn.model_selection import cross_val_score
from sklearn.model_selection import train_test_split
from appadmin.models import *
# from sklearn.metrics import accuracy_score

# Create your views here. 
def admindashboard(request):
    pending_users_count = User.objects.filter(User_status="pending").count()
    rejected_users_count = User.objects.filter(User_status="pending").count()
    all_users_count = User.objects.all().count()
    predict_count = User2.objects.all().count()
    return render(request,'admintemplate/admin-dashboard.html', {'p':pending_users_count, 'a':all_users_count, 'pc':predict_count})

def pendingusers(request):
    pending = User.objects.filter(User_status="pending")
    return render(request,'admintemplate/admin-pendingusers.html',{'pen': pending})

def accept(request,id):
    status_update = User.objects.get(User_id=id)
    status_update.User_status = "Accepted"
    status_update.save()
    messages.success(request,"User Accepted")
    return redirect('pendingusers')

def reject(request,idd):
    status = User.objects.get(User_id=idd)
    status.User_status = "Rejected"
    status.save()
    messages.warning(request,"User Rejected")
    return redirect('pendingusers')

def allusers(request):
    all_users = User.objects.all().order_by("User_id")
    return render(request,'admintemplate/admin-allusers.html', {"allu":all_users})

def delete_user(request,id3):
    user_delete = User.objects.get(User_id = id3).delete()
    messages.info(request,"User Deleted")
    return redirect('allusers')

def change_status(request,id4):
    change_status = User.objects.get(User_id = id4)
    if change_status.User_status=="accepted":
        change_status.User_status="rejected"
        
        change_status.save()
        messages.info(request,"Status Changed")
        return redirect('allusers')
    else :
        change_status.User_status="accepted"
        change_status.save()    
        messages.info(request,"Status Changed")
        return redirect('allusers')

def uploaddataset(request):
    if request.method == 'POST':
        file = request.FILES['fileInput']
        file_size = file.size
        uploaddata.objects.create(File_size = file_size, Image = file)
        messages.success(request,"Dataset Uploaded")
        return redirect('viewdataset')
    return render(request,'admintemplate/admin-uploaddataset.html')

def viewdataset(request):
    dataset = uploaddata.objects.all().order_by("Admin_id")
    return render(request,'admintemplate/admin-viewdataset.html', {"data":dataset})

def viewdatasetbtn(request, id):
    dataset = uploaddata.objects.get(Admin_id=id)
    return render(request,'admintemplate/admin-viewdataset.html')

def delete_dataset(request, id5):
    dataset = uploaddata.objects.get(Admin_id = id5).delete()
    messages.info(request,"Dataset Deleted")
    return redirect('viewdataset')

def view_dataset(request, id6):
    # viewdata = uploaddata.objects.get(Admin_id = id6)
    return redirect('viewdataset')

def randomforestalgo(request):
    return render(request,'admintemplate/admin-randomforest-al.html')

def randombtn(request):
    df=pd.read_csv('heart_clean.csv')
    X=df.drop(columns='HeartDisease')
    Y=df['HeartDisease']

    x_train,x_test,y_train,y_test=train_test_split(X,Y,random_state=42,test_size=0.2)



    rfc=RandomForestClassifier(random_state=42)
    rfc.fit(x_train,y_train)

    # prediction
    test_prediction= rfc.predict(x_test)

    # evaluation
    accuracy = round(accuracy_score(y_test,test_prediction)*100, 2)
    precession = round(precision_score(test_prediction,y_test,average = 'macro')*100, 2)
    f1_Score = round(f1_score(test_prediction,y_test,average = 'macro')*100, 2)
    recall= round(recall_score(test_prediction,y_test,average = 'macro')*100, 2)
    name = 'Random Forest'
    randomforest.objects.create(Accuracy=accuracy, Precession = precession, F1_Score = f1_Score,Recall = recall, Name =name)
    data = randomforest.objects.last()
    messages.success(request, 'Algorithm executed Successfully')
    return render(request,'admintemplate/admin-randomforest-al.html',{'i':data})

def decisiontreealgo(request):
    return render(request,'admintemplate/admin-decisiontree-al.html')


# Decision Tree
def decisionbtn(request):
    # aa = uploaddata.objects.get()
    # print(aa.Image)
    df=pd.read_csv('heart_clean.csv')
    # df=pd.read_csv(aa.Image)
    X=df.drop(columns='HeartDisease')
    Y=df['HeartDisease']

    x_train,x_test,y_train,y_test=train_test_split(X,Y,random_state=42,test_size=0.2)

    dt=DecisionTreeClassifier(random_state=42)
    dt.fit(x_train,y_train)

    # prediction
    test_prediction= dt.predict(x_test)

    # evaluation
    accuracy = round(accuracy_score(y_test,test_prediction)*100, 2)
    precession = round(precision_score(test_prediction,y_test,average = 'macro')*100, 2)
    f1_Score = round(f1_score(test_prediction,y_test,average = 'macro')*100, 2)
    recall= round(recall_score(test_prediction,y_test,average = 'macro')*100, 2)
    name = 'decisiontree'
    decisiontree.objects.create(Accuracy=accuracy, Precession = precession, F1_Score = f1_Score,Recall = recall, Name =name)
    data = decisiontree.objects.last()
    messages.success(request, 'Algorithm executed Successfully')
    return render(request,'admintemplate/admin-decisiontree-al.html', {'i':data})

def logisticregessionalgo(request):
    return render(request,'admintemplate/admin-logisticregression-al.html')

#logisticbtn

def logisticbtn(request):
    df=pd.read_csv('heart_clean.csv')
    X=df.drop(columns='HeartDisease')
    Y=df['HeartDisease']

    x_train,x_test,y_train,y_test=train_test_split(X,Y,random_state=42,test_size=0.2)

    lr=LogisticRegression(random_state=42)
    lr.fit(x_train,y_train)

    # prediction
    test_prediction= lr.predict(x_test)

    # evaluation
    print('Accuracy:',accuracy_score(y_test,test_prediction)*100)
    print('Precision:',precision_score(test_prediction,y_test,average = 'macro')*100)
    print('Recall:',recall_score(test_prediction,y_test,average = 'macro')*100)
    print('F1_score:',f1_score(test_prediction,y_test,average = 'macro')*100)

    accuracy = round(accuracy_score(y_test,test_prediction)*100, 2)
    precession = round(precision_score(test_prediction,y_test,average = 'macro')*100, 2)
    f1_Score = round(f1_score(test_prediction,y_test,average = 'macro')*100, 2)
    recall= round(recall_score(test_prediction,y_test,average = 'macro')*100, 2)
    name = 'Logisticregression'
    Logisticregression.objects.create(Accuracy=accuracy, Precession = precession, F1_Score = f1_Score,Recall = recall, Name =name)
    data = Logisticregression.objects.last()
    messages.success(request, 'Algorithm executed Successfully')
    return render(request,'admintemplate/admin-logisticregression-al.html',{'i':data})

def svmalgo(request):
    return render(request,'admintemplate/admin-svm-al.html')

#svmalgobtn
def svmalgobtn(request):
    df=pd.read_csv('heart_clean.csv')
    X=df.drop(columns='HeartDisease')
    Y=df['HeartDisease']

    x_train,x_test,y_train,y_test=train_test_split(X,Y,random_state=42,test_size=0.2)

    svm=SVC(random_state=42)
    svm.fit(x_train,y_train)

    # prediction
    test_prediction= svm.predict(x_test)

    # evaluation
    accuracy = round(accuracy_score(y_test,test_prediction)*100, 2)
    precession = round(precision_score(test_prediction,y_test,average = 'macro')*100, 2)
    f1_Score = round(f1_score(test_prediction,y_test,average = 'macro')*100, 2)
    recall= round(recall_score(test_prediction,y_test,average = 'macro')*100, 2)
    name = 'SVM'
    SVM.objects.create(Accuracy=accuracy, Precession = precession, F1_Score = f1_Score,Recall = recall, Name =name)
    data = SVM.objects.last()
    
    messages.success(request, 'Algorithm executed Successfully')
    return render(request,'admintemplate/admin-svm-al.html',{'i': data})

def naivebayesalgo(request):
    return render(request,'admintemplate/admin-naivebayes-al.html')

#naivebtn
def naivebtn(request):
    df=pd.read_csv('heart_clean.csv')
    X=df.drop(columns='HeartDisease')
    Y=df['HeartDisease']

    x_train,x_test,y_train,y_test=train_test_split(X,Y,random_state=42,test_size=0.2)

    nb=BernoulliNB()
    nb.fit(x_train,y_train)

    # prediction
    test_prediction= nb.predict(x_test)

    # evaluation
    print('Accuracy:',accuracy_score(y_test,test_prediction)*100)
    print('Precision:',precision_score(test_prediction,y_test,average = 'macro')*100)
    print('Recall:',recall_score(test_prediction,y_test,average = 'macro')*100)
    print('F1_score:',f1_score(test_prediction,y_test,average = 'macro')*100)

    # data = .objects.get(NB_ID=1)
    accuracy = round(accuracy_score(y_test,test_prediction)*100, 2)
    precession = round(precision_score(test_prediction,y_test,average = 'macro')*100, 2)
    f1_Score = round(f1_score(test_prediction,y_test,average = 'macro')*100, 2)
    recall= round(recall_score(test_prediction,y_test,average = 'macro')*100, 2)
    name = 'Naive Bayes'
    Naive_Bayes.objects.create(Accuracy=accuracy, Precession = precession, F1_Score = f1_Score,Recall = recall, Name =name)
    data = Naive_Bayes.objects.last()
    messages.success(request, 'Algorithm executed Successfully')
    return render(request,'admintemplate/admin-naivebayes-al.html',{'i': data})

def knnalgo(request):
    return render(request,'admintemplate/admin-knn-al.html')

#knnbtn
def knnbtn(request):
    df=pd.read_csv('heart_clean.csv')
    X=df.drop(columns='HeartDisease')
    Y=df['HeartDisease']

    x_train,x_test,y_train,y_test=train_test_split(X,Y,random_state=42,test_size=0.2)

    knn=KNeighborsClassifier()
    knn.fit(x_train,y_train)

    # prediction
    test_prediction= knn.predict(x_test)

    # evaluation
    accuracy = round(accuracy_score(y_test,test_prediction)*100, 2)
    precession = round(precision_score(test_prediction,y_test,average = 'macro')*100, 2)
    f1_Score = round(f1_score(test_prediction,y_test,average = 'macro')*100, 2)
    recall= round(recall_score(test_prediction,y_test,average = 'macro')*100, 2)
    name = 'KNN'
    KNN.objects.create(Accuracy=accuracy, Precession = precession, F1_Score = f1_Score,Recall = recall, Name =name)
    data = KNN.objects.last()
    messages.success(request, 'Algorithm executed Successfully')
    return render(request,'admintemplate/admin-knn-al.html',{'i': data})

def comparisiongraph(request):
    return render(request,'admintemplate/admin-comparision-gr.html')

def adminlogout(request):
    messages.warning(request,"Logged out")
    return redirect('admin')

import pandas as pd
#view_dataset_btn
def view_dataset_btn(request):
    
    return render(request,'admintemplate/admin-viewdataset.html')

def view_view(request):
    # df=pd.read_csv('heart.csv')
    data = uploaddata.objects.last()
    print(data,type(data),'sssss')
    file = str(data.Image)
    df = pd.read_csv(f'./media/{file}')
    table = df.to_html(table_id='data_table')
    return render(request,'admintemplate/admin-view-view.html', {'t':table})

# Admin Comparison graph
def cgraph(req):
    details = randomforest.objects.last()
    a = details.Accuracy
    deatails1 = decisiontree.objects.last()
    b = deatails1.Accuracy
    details2 = Logisticregression.objects.last()
    c = details2.Accuracy
    deatails3 = SVM.objects.last()
    d = deatails3.Accuracy
    details4 = Naive_Bayes.objects.last()
    e = details4.Accuracy
    deatails5 = KNN.objects.last()
    f = deatails5.Accuracy
    return render(req, 'admintemplate/admin-comparision-gr.html', {'r':a,'d':b,'l':c,'s':d,'n':e,'k':f})
