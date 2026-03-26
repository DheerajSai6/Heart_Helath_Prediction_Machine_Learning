from django.shortcuts import render,redirect
import pandas as pd
from appuser.models import *
from django.contrib import messages
import pickle


import pandas as pd
from sklearn.model_selection import train_test_split
from sklearn.ensemble import RandomForestClassifier
from sklearn.metrics import accuracy_score, precision_score, f1_score, recall_score
from sklearn.preprocessing import LabelEncoder

from appadmin.models import Heart_Data
from sklearn.model_selection import train_test_split
from sklearn.ensemble import RandomForestClassifier  
from sklearn.metrics import accuracy_score, f1_score,precision_score,recall_score
from appadmin.models import *
import matplotlib.pyplot as plt
import io, base64
# Create your views here.



def login(request):
    if request.method == "POST":
        uemail=request.POST.get("lemail")
        upassword=request.POST.get("lpassword")
        try:
            user_data = User.objects.get(Email=uemail,Password=upassword, User_status = 'accepted')
            request.session["User_id"] = user_data.User_id
            messages.success(request,"Login Successfully")
            return redirect("dashboard")
        except:
            messages.error(request,"Login Unsuccessful")
            return redirect("login")
    return render(request, 'maintemplate/main-user.html')


def userlogout(req):
    messages.warning(req, "Logged Out")
    return redirect('login')

def register(request):
    if request.method == "POST" and request.FILES['image']:
        firstname=request.POST.get("funame")
        lastname=request.POST.get("lname")
        age=request.POST.get("Age")
        email=request.POST.get("Email")
        mobile=request.POST.get("Phone")
        address=request.POST.get("Address")
        password = request.POST.get('myPwd')
        myfile=request.FILES['image']
        print(firstname,age,email,mobile,address,myfile,password)
        User.objects.create(First_name = firstname, Age = age, Email= email, Address = address, Phone = mobile, Password = password, Image = myfile, Last_name = lastname)
        messages.success(request,"Registered Successful")
        return redirect('login')
    return render(request,'usertemplate/user-register.html')

def dashboard(request):
    field_data = User2.objects.all().count()
    return render(request,'usertemplate/user-dashboard.html', {'x' : field_data})
def predict(request):
    if request.method == "POST":



        age = int(request.POST.get("f1"))
        sex = int(request.POST.get("f2"))
        cp = int(request.POST.get("f3"))
        trestbps = int(request.POST.get("f4"))
        chol = int(request.POST.get("f5"))
        fbs = int(request.POST.get("f6"))
        restecg = int(request.POST.get("f7"))
        thalach = int(request.POST.get("f8"))
        exang = int(request.POST.get("f9"))
        oldpeak = float(request.POST.get("f10"))
        slope = int(request.POST.get("f11"))


        Heart_Data.objects.create(
            Age=age,
            Sex=sex,
            ChestPainType=cp,
            RestingBP=trestbps,
            Cholesterol=chol,
            FastingBS=fbs,
            RestingECG=restecg,
            MaxHR=thalach,
            ExerciseAngina=exang,
            Oldpeak=oldpeak,
            ST_Slope=slope
        )

       
        df = pd.read_csv("heart.csv")

        # Encode categorical columns
        cat_cols = ['Sex', 'ChestPainType', 'RestingECG', 'ExerciseAngina', 'ST_Slope']
        for col in cat_cols:
            le = LabelEncoder()
            df[col] = le.fit_transform(df[col])

        X = df.drop(columns="HeartDisease")
        y = df["HeartDisease"]

        X_train, X_test, y_train, y_test = train_test_split(
            X, y, test_size=0.2, random_state=42
        )

        model = RandomForestClassifier(n_estimators=200, random_state=42)
        model.fit(X_train, y_train)


        y_pred = model.predict(X_test)

        accuracy = round(accuracy_score(y_test, y_pred) * 100, 2)
        precision = round(precision_score(y_test, y_pred) * 100, 2)
        f1 = round(f1_score(y_test, y_pred) * 100, 2)
        recall = round(recall_score(y_test, y_pred) * 100, 2)

        new_data = pd.DataFrame([[
            age, sex, cp, trestbps, chol,
            fbs, restecg, thalach, exang, oldpeak, slope
        ]], columns=X.columns)

        prediction = model.predict(new_data)[0]
        prob = model.predict_proba(new_data)[0][1]

        probability = round(prob * 100, 2)
        safe_prob = round((1 - prob) * 100, 2)


        if probability < 30:
            risk_level = "Low Risk"
            guidance = "Maintain healthy lifestyle, balanced diet, and yearly heart checkups."
        elif probability < 70:
            risk_level = "Medium Risk"
            guidance = "Start regular exercise, reduce cholesterol, monitor BP & sugar."
        else:
            risk_level = "High Risk"
            guidance = "Consult a cardiologist immediately. Avoid stress, control diet, monitor vitals."


        importances = model.feature_importances_
        feature_map = dict(zip(X.columns, importances))

        age_imp = round(feature_map['Age'] * 100, 2)
        chol_imp = round(feature_map['Cholesterol'] * 100, 2)
        hr_imp = round(feature_map['MaxHR'] * 100, 2)
        oldpeak_imp = round(feature_map['Oldpeak'] * 100, 2)
        bp_imp = round(feature_map['RestingBP'] * 100, 2)


        context = {
            "prediction": prediction,
            "probability": probability,
            "safe_prob": safe_prob,
            "risk_level": risk_level,
            "guidance": guidance,

            # Model metrics
            "acc": accuracy,
            "pre": precision,
            "f1": f1,
            "call": recall,

            # Explainability values
            "age_imp": age_imp,
            "chol_imp": chol_imp,
            "hr_imp": hr_imp,
            "oldpeak_imp": oldpeak_imp,
            "bp_imp": bp_imp,
        }

        return render(request, "usertemplate/user-predict.html", context)

    return render(request, "usertemplate/user-predict.html")

def profile(request):
    user_id=request.session["User_id"]
    user=User.objects.get(User_id=user_id)
    if request.method=="POST":
        username= request.POST.get('uname')
        phonenumber= request.POST.get('uphone')
        email= request.POST.get('uemail')
        age= request.POST.get('uage')
        address= request.POST.get('uaddress')
        lname = request.POST.get('ulname')
        # img=request.FILES["uimage"]
        user.First_name = username
        user.Age = age
        user.Address = address
        user.Phone = phonenumber
        user.Last_name = lname

        if len(request.FILES)!=0:
            img=request.FILES["img"]
            user.Image=img
            user.First_name=username
            user.Phone=phonenumber
            user.Age=age
            user.Address=address
            user.Last_name = lname
            user.save()
        else:            
            user.First_name=username
            # user.Last_name = lname
            user.Age=age
            user.save()
    context = {"i":user}
    return render(request,'usertemplate/user-profile.html', context)

def result(request):
    return render(request,'usertemplate/user-result.html')

from django.http import HttpResponse
from reportlab.lib.pagesizes import letter
from reportlab.pdfgen import canvas

def download_pdf(request):
    from django.http import HttpResponse
    from reportlab.platypus import SimpleDocTemplate, Paragraph, Spacer, Image, Table
    from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
    from reportlab.lib.enums import TA_CENTER
    import matplotlib.pyplot as plt
    import io


    prediction = request.GET.get('prediction')
    probability = float(request.GET.get('probability', 0))
    risk_level = request.GET.get('risk_level')
    guidance = request.GET.get('guidance')

    # Feature importance values (passed from template link if needed)
    age_imp = float(request.GET.get('age_imp', 0))
    chol_imp = float(request.GET.get('chol_imp', 0))
    hr_imp = float(request.GET.get('hr_imp', 0))
    oldpeak_imp = float(request.GET.get('oldpeak_imp', 0))
    bp_imp = float(request.GET.get('bp_imp', 0))

    safe_prob = 100 - probability

 
    response = HttpResponse(content_type='application/pdf')
    response['Content-Disposition'] = 'attachment; filename="heart_report.pdf"'

    doc = SimpleDocTemplate(response)

    styles = getSampleStyleSheet()
    styles.add(ParagraphStyle(name='Center', alignment=TA_CENTER, fontSize=16, spaceAfter=20))

    elements = []

    elements.append(Paragraph("<b>Heart Disease Risk Prediction Report</b>", styles['Center']))
    elements.append(Spacer(1, 12))

 
    data = [
        ["Prediction", prediction],
        ["Risk Probability", f"{probability}%"],
        ["Risk Level", risk_level],
    ]

    table = Table(data, colWidths=[200, 200])
    elements.append(table)
    elements.append(Spacer(1, 20))


    fig1, ax1 = plt.subplots()
    ax1.pie([probability, safe_prob], labels=["Risk", "Safe"], autopct="%1.1f%%",
            wedgeprops=dict(width=0.4))
    ax1.set_title("Risk Distribution")

    donut_buffer = io.BytesIO()
    plt.savefig(donut_buffer, format='png', bbox_inches='tight')
    plt.close(fig1)
    donut_buffer.seek(0)

    elements.append(Paragraph("<b>Risk Visualization</b>", styles['Heading2']))
    elements.append(Image(donut_buffer, width=300, height=300))
    elements.append(Spacer(1, 20))

  
    fig2, ax2 = plt.subplots()
    features = ["Age", "Cholesterol", "MaxHR", "Oldpeak", "BP"]
    values = [age_imp, chol_imp, hr_imp, oldpeak_imp, bp_imp]

    ax2.bar(features, values)
    ax2.set_title("Why This Risk?")
    ax2.set_ylabel("Impact")

    bar_buffer = io.BytesIO()
    plt.savefig(bar_buffer, format='png', bbox_inches='tight')
    plt.close(fig2)
    bar_buffer.seek(0)

    elements.append(Paragraph("<b>Feature Impact Analysis</b>", styles['Heading2']))
    elements.append(Image(bar_buffer, width=400, height=300))
    elements.append(Spacer(1, 20))

 
    elements.append(Paragraph("<b>Medical Guidance</b>", styles['Heading2']))
    elements.append(Paragraph(guidance, styles['Normal']))

  
    doc.build(elements)

    return response