import pandas as pd 
from sklearn.feature_extraction.text import TfidfVectorizer 
from sklearn.model_selection import train_test_split 
from sklearn.naive_bayes import MultinomialNB 
from sklearn.metrics import accuracy_score 
from sklearn import metrics 
 
data=pd.read_csv('C:/Users/HP/Downloads/lab5.csv',names=['message','label']) 
print('The dataset is',data) 
print('The dimensions of the dataset',data.shape) 
data['labelnum']=data.label.map({'pos':1,'neg':0}) 
X=data.message 
y=data.labelnum 
print(X) 
print(y) 
vectorizer = TfidfVectorizer() 
data = vectorizer.fit_transform(X) 
print('\n the Features of dataset:\n') 

print('\n Train Test Split') 
xtrain,xtest,ytrain,ytest = train_test_split(data,y,test_size=0.3,random_state=42) 
print('\n the total number of training data:',ytrain.shape) 
print('\n the total number of test data:',ytest.shape) 
clf=MultinomialNB().fit(xtrain,ytrain) 
predict=clf.predict(xtest) 
predicted=clf.predict(xtest) 
print('\n Accuracy of the classifier is',metrics.accuracy_score(ytest,predicted)) 
print('\nConfusion Matrix is\n',metrics.confusion_matrix(ytest,predicted)) 
print('\n classification report is\n',metrics.classification_report(ytest,predicted))
print('\n Value of precision is\n',metrics.precision_score(ytest,predicted)) 
print('\n Value of recall is\n',metrics.recall_score(ytest,predicted)) 