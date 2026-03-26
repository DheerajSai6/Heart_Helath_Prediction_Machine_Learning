from django.db import models

# Create your models here.
class uploaddata(models.Model):
    Admin_id = models.AutoField(primary_key=True)
    Image = models.FileField(db_column="Files",upload_to='Dataset',null=True)
    File_size = models.CharField(max_length = 100,null=True)
    Date = models.DateField(auto_now = True, null=True)
    Time = models.TimeField(auto_now = True, null=True)
    class Meta:
        db_table = 'upload_details'

class randomforest(models.Model):
    RF_ID = models.AutoField(primary_key=True)
    Accuracy = models.TextField(max_length=100)
    Precession = models.TextField(max_length=100)
    F1_Score = models.TextField(max_length=100)
    Recall = models.TextField(max_length=100)
    Name = models.TextField(max_length=100, null=True)

    class Meta:
        db_table = 'randomforest'
        
class decisiontree(models.Model):
    DT_ID = models.AutoField(primary_key=True)
    Accuracy = models.TextField(max_length=100)
    Precession = models.TextField(max_length=100)
    F1_Score = models.TextField(max_length=100)
    Recall = models.TextField(max_length=100)
    Name = models.TextField(max_length=100, null=True)
    class Meta:
        db_table = 'decisiontree'

class Logisticregression(models.Model):
    LR_ID = models.AutoField(primary_key=True)
    Accuracy = models.TextField(max_length=100)
    Precession = models.TextField(max_length=100)
    F1_Score = models.TextField(max_length=100)
    Recall = models.TextField(max_length=100)
    Name = models.TextField(max_length=100, null=True)
    class Meta:
        db_table = 'logisticregression'

class SVM(models.Model):
    SVM_ID = models.AutoField(primary_key=True)
    Accuracy = models.TextField(max_length=100)
    Precession = models.TextField(max_length=100)
    F1_Score = models.TextField(max_length=100)
    Recall = models.TextField(max_length=100)
    Name = models.TextField(max_length=100, null=True)
    class Meta:
        db_table = 'svm'

class Naive_Bayes(models.Model):
    NB_ID = models.AutoField(primary_key=True)
    Accuracy = models.TextField(max_length=100)
    Precession = models.TextField(max_length=100)
    F1_Score = models.TextField(max_length=100)
    Recall = models.TextField(max_length=100)
    Name = models.TextField(max_length=100, null=True)
    class Meta:
        db_table = 'naive_bayes'

class KNN(models.Model):
    KNN_ID = models.AutoField(primary_key=True)
    Accuracy = models.TextField(max_length=100)
    Precession = models.TextField(max_length=100)
    F1_Score = models.TextField(max_length=100)
    Recall = models.TextField(max_length=100)
    Name = models.TextField(max_length=100, null=True)
    class Meta:
        db_table = 'knn'

        #Age Sex ChestPainType  RestingBP  Cholesterol  FastingBS RestingECG  MaxHR ExerciseAngina  Oldpeak ST_Slope  HeartDisease
class Heart_Data(models.Model):
    HD_ID = models.AutoField(primary_key=True)
    Age = models.IntegerField(max_length=100)
    Sex = models.IntegerField(max_length=100)
    ChestPainType = models.IntegerField(max_length=100)
    RestingBP = models.IntegerField(max_length=100)
    Cholesterol = models.IntegerField(max_length=100)
    FastingBS = models.IntegerField(max_length=100)
    RestingECG = models.IntegerField(max_length=100)
    MaxHR = models.IntegerField(max_length=100)
    ExerciseAngina = models.IntegerField(max_length=100)
    Oldpeak = models.IntegerField(max_length=100)
    ST_Slope = models.IntegerField(max_length=100)
    HeartDisease = models.IntegerField(max_length=100,null=True)
    class Meta: 
        db_table = 'heart_data'
        