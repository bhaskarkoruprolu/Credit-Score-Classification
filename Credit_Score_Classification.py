import pandas as pd
import numpy as np
import plotly.express as px
import plotly.graph_objects as go
import plotly.io as pio
pio.templates.default = "plotly_white"
pio.renderers.default = 'svg'
#%%
data = pd.read_csv(r"G:\DATA SCIENCE\Linkedin Projects\Credit Score Classification\train.csv")
print(data.head())

#%% info about data

print(data.info())

#%%check for nulls

print(data.isnull().sum()) #no null values

#%%lets have a look at credit score values

data["Credit_Score"].value_counts()

#%% Data Exploration
#lets check for occupation impact on credit score
fig = px.box(data,x="Occupation", color = "Credit_Score",
             title="Credit score based on occupation",
             color_discrete_map= {'Poor':'red',
                                  'Standard':'yellow',
                                  'Good':'green'})
fig.show()
#occupation dous not have impact on credit score

#%%
#lets check with annual income

fig = px.box(data, x="Credit_Score", y="Annual_Income",
             color="Credit_Score",
             title="Credit Score based on Annula Income",
             color_discrete_map={"Poor":"red",
                                 "Standard":"yellow",
                                 "Good":"green"})
fig.update_traces(quartilemethod="exclusive")
fig.show()
# more annual incoem better the credit score is.

#%%
#lets check with monthly income

fig = px.box(data, x="Credit_Score", y="Monthly_Inhand_Salary",
             color="Credit_Score",
             title="Credit Score based on monthly income",
             color_discrete_map={"Poor":"red",
                                 "Standard":"yellow",
                                 "Good":"green"})
fig.update_traces(quartilemethod="exclusive")
fig.show()
#here also more monthly inhand slary better the credit score is.


#%%
#now lets look at number of bank account impact on credit score.
fig = px.box(data, x="Credit_Score", y="Num_Bank_Accounts",
             color="Credit_Score",
             title="Credit Score based on num of bank accounts",
             color_discrete_map={"Poor":"red",
                                 "Standard":"yellow",
                                 "Good":"green"})
fig.update_traces(quartilemethod="exclusive")
fig.show()
#people with more bank accounts are bad at maintaing their credit score.
# more than 5 bank accounts is bad for good credit score.

#%%
#lets check with number of credit cards.
fig = px.box(data, x="Credit_Score", y="Num_Credit_Card",
             color="Credit_Score",
             title="Credit Score based on num of credit cards",
             color_discrete_map={"Poor":"red",
                                 "Standard":"yellow",
                                 "Good":"green"})
fig.update_traces(quartilemethod="exclusive")
fig.show()
#similarly like bank accounts more credit cards is not good sign of good credit score
#3-5 credit cars is good for credit scoremaintainence.

#%%
#lets check with avg interest on loans and emi
fig = px.box(data, x="Credit_Score", y="Interest_Rate",
             color="Credit_Score",
             title="Credit Score based on interest on loans",
             color_discrete_map={"Poor":"red",
                                 "Standard":"yellow",
                                 "Good":"green"})
fig.update_traces(quartilemethod="exclusive")
fig.show()
#if the avg interest rate is 4-11% credit score is good. 
#having higher interest rate is bad for credit score.

#%%
#now lets check with number of loans taken from banks.
fig = px.box(data, x="Credit_Score", y="Num_of_Loan",
             color="Credit_Score",
             title="Credit Score based on num of loans",
             color_discrete_map={"Poor":"red",
                                 "Standard":"yellow",
                                 "Good":"green"})
fig.update_traces(quartilemethod="exclusive")
fig.show()
# taking on 1-3 loans is good for credit score. 
#haveing more than 3 loans impack credit score negatively.

#%%
# lets check with delay in payments

fig = px.box(data, x="Credit_Score", y="Delay_from_due_date",
             color="Credit_Score",
             title="Credit Score based on delay in payments",
             color_discrete_map={"Poor":"red",
                                 "Standard":"yellow",
                                 "Good":"green"})
fig.update_traces(quartilemethod="exclusive")
fig.show()

'''delay your credit card payment 5 – 14 days from the due date. 
Delaying your payments for more than 17 days 
from the due date will impact your credit scores negatively.'''

#%%
# lets check for frequently delaying payments 
fig = px.box(data, x="Credit_Score", y="Num_of_Delayed_Payment",
             color="Credit_Score",
             title="Credit Score based on delay in payments",
             color_discrete_map={"Poor":"red",
                                 "Standard":"yellow",
                                 "Good":"green"})
fig.update_traces(quartilemethod="exclusive")
fig.show()
'''So delaying 4 – 12 payments from the due date will not affect
 your credit scores. But delaying more than 12 payments from 
 the due date will affect your credit scores negatively.'''
 
#%%
#lets check for having more debt will affect credit scores or not
fig = px.box(data, 
             x="Credit_Score", 
             y="Outstanding_Debt", 
             color="Credit_Score", 
             title="Credit Scores Based on Outstanding Debt",
             color_discrete_map={'Poor':'red',
                                 'Standard':'yellow',
                                 'Good':'green'})
fig.update_traces(quartilemethod="exclusive")
fig.show()
'''An outstanding debt of $380 – $1150 will not affect your 
credit scores. But always having a debt of more than $1338 will 
affect your credit scores negatively.'''

#%%
#lets check with high credit utilization
fig = px.box(data, 
             x="Credit_Score", 
             y="Credit_Utilization_Ratio", 
             color="Credit_Score",
             title="Credit Scores Based on Credit Utilization Ratio", 
             color_discrete_map={'Poor':'red',
                                 'Standard':'yellow',
                                 'Good':'green'})
fig.update_traces(quartilemethod="exclusive")
fig.show()
'''Credit utilization ratio means your total debt divided by 
your total available credit.
 According to the above figure, 
your credit utilization ratio doesn’t affect your credit scores'''

#%%
#let’s see how the credit history age of a person affects credit scores
fig = px.box(data, 
             x="Credit_Score", 
             y="Credit_History_Age", 
             color="Credit_Score", 
             title="Credit Scores Based on Credit History Age",
             color_discrete_map={'Poor':'red',
                                 'Standard':'yellow',
                                 'Good':'green'})
fig.update_traces(quartilemethod="exclusive")
fig.show() 
'''having a long credit history results in better credit scores'''

#%%
#let’s see how many EMIs you can have in a month
fig = px.box(data, 
             x="Credit_Score", 
             y="Total_EMI_per_month", 
             color="Credit_Score", 
             title="Credit Scores Based on Total Number of EMIs per Month",
             color_discrete_map={'Poor':'red',
                                 'Standard':'yellow',
                                 'Good':'green'})
fig.update_traces(quartilemethod="exclusive")
fig.show()
'''The number of EMIs you are paying in a month doesn’t affect 
much on credit scores'''

#%%
#let’s see if your monthly investments affect
fig = px.box(data, 
             x="Credit_Score", 
             y="Amount_invested_monthly", 
             color="Credit_Score", 
             title="Credit Scores Based on Amount Invested Monthly",
             color_discrete_map={'Poor':'red',
                                 'Standard':'yellow',
                                 'Good':'green'})
fig.update_traces(quartilemethod="exclusive")
fig.show()
'''The amount of money you invest monthly doesn’t affect your
 credit scores a lot.'''
 
#%%
#lets see for low amount at the end of the month affects credit scores
fig = px.box(data, 
             x="Credit_Score", 
             y="Monthly_Balance", 
             color="Credit_Score", 
             title="Credit Scores Based on Monthly Balance Left",
             color_discrete_map={'Poor':'red',
                                 'Standard':'yellow',
                                 'Good':'green'})
fig.update_traces(quartilemethod="exclusive")
fig.show()
'''So, having a high monthly balance in your account at the end
 of the month is good for your credit scores. A monthly balance 
 of less than $250 is bad for credit scores.
 '''
 
#%%
'''credit mix is importatnt parameter, it is in catagoricacl data type 
lets convert into numerical value'''
data["Credit_Mix"]=data["Credit_Mix"].map({"Standard":1,
                                           "Good":2,"Bad":0})

#%%train  test split
from sklearn.model_selection import train_test_split
x = np.array(data[["Annual_Income", "Monthly_Inhand_Salary", 
                   "Num_Bank_Accounts", "Num_Credit_Card", 
                   "Interest_Rate", "Num_of_Loan", 
                   "Delay_from_due_date", "Num_of_Delayed_Payment", 
                   "Credit_Mix", "Outstanding_Debt", 
                   "Credit_History_Age", "Monthly_Balance"]])
y = np.array(data[["Credit_Score"]])


xtrain, xtest, ytrain, ytest = train_test_split(x, y, 
                                                    test_size=0.33, 
                                                    random_state=42)


#%%   model
from sklearn.ensemble import RandomForestClassifier
model = RandomForestClassifier()
model.fit(xtrain, ytrain)
#%% Predict
print("Credit Score Prediction : ")
a = float(input("Annual Income: "))
b = float(input("Monthly Inhand Salary: "))
c = float(input("Number of Bank Accounts: "))
d = float(input("Number of Credit cards: "))
e = float(input("Interest rate: "))
f = float(input("Number of Loans: "))
g = float(input("Average number of days delayed by the person: "))
h = float(input("Number of delayed payments: "))
i = input("Credit Mix (Bad: 0, Standard: 1, Good: 3) : ")
j = float(input("Outstanding Debt: "))
k = float(input("Credit History Age: "))
l = float(input("Monthly Balance: "))

features = np.array([[a,b,c,d,e,f,g,h,i,j,k,l]])
print("Predicted Credit score =", model.predict(features))