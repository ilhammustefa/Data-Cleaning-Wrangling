#!/usr/bin/env python
# coding: utf-8

# In[3]:


import pandas as pd
import numpy as np

data = {
         'Patient_ID':['P001','P002','P003','P004','P004'],
         'Full_Name':['Abebe Kebede',' Hana Tesfaye ','Samuel Bekele','Meron Alemu','Meron Alemu'],
         'Age':[35,np.nan,42,29,29],
         'Address':['Bole Road, Addis Ababa, Bole, 03, H125',
                  'CMC Road, Addis Ababa, Yeka, 10, H201',
                  'Piassa, Addis Ababa, Arada, 01, H505',
                  'Megenagna, Addis Ababa, Bole, 05, H901',
                  'Megenagna, Addis Ababa, Bole, 05, H901']
 }


df = pd.DataFrame(data)
# 1. Display the dataset
print(df)

# 2. Find the number of missing values in each column
df.isnull().sum()

 # 3. Replace missing ages with the mean age
df["Age"] = df["Age"].fillna(round(df["Age"].mean(), 0))

 # 4. Remove duplicate rows
df = df.drop_duplicates()

 # 5. Remove leading and trailing spaces from Full_Name
df["Full_Name"] = df["Full_Name"].str.strip()

# 6. Split Full_Name into First_Name and Last_Name
df["First_Name"] = df["Full_Name"].apply(lambda x: x.split(" ", 1)[0])
df["Last_Name"] = df["Full_Name"].apply(lambda x: x.split(" ", 1)[1])

# 7. Split Address into Street, City, Subcity, Woreda, and House_No.
columns = ["Street", "City", "Subcity", "Woreda", "House_No"]
df[columns] = df["Address"].str.split(", ", expand=True)
df[columns] = df[columns].apply(lambda x: x.str.strip())

print(df)
# 8. Display the cleaned dataset.
df

             # Exercise 2: Online Store Sales Report
data = {
'Month':['Jan','Jan','Feb','Feb','Mar','Mar'],
'Product':['Laptop','Phone','Laptop','Phone','Laptop','Phone'],
'Sales':[15,np.nan,18,20,15,25]
}

df = pd.DataFrame(data)

# 1. Display dataset
print(df)

# 2. Identify missing values
print(df.isnull())

# 3. Replace missing sales with zero
df['Sales'] = df['Sales'].fillna(0)

# 4. Calculate total sales
total_sales = df['Sales'].sum()
print("\nTotal Sales:", total_sales)

# 5. Create pivot table
pivot = pd.pivot_table(df,index='Month',columns='Product',values='Sales')
print(pivot)

# 6. Replace missing values in the pivot table with zero
pivot = pivot.fillna(0)
print(pivot)

# 7. Month with highest total sales
Highest_Sales = df.groupby('Month')['Sales'].sum().idxmax()
print('\nHighest Sales Month:',Highest_Sales)

          # Exercise 3: Employee Email Processing 1,3,5
data = {
'Employee_ID':['E1','E2','E3','E4'],
'Email':[
'abebe@gmail.com',
'hana@yahoo.com',
'samuel@outlook.com',
'meron@gmail.com'
]
}

df = pd.DataFrame(data)

# 1. Split Email into Username and Domain
df[["Username", "Domain"]] = df["Email"].str.split("@", expand=True)

# 2. Convert usernames to uppercase
df['Username'] = df['Username'].str.upper()

# 3. Create a Company_Email column ending with "@company.com"
df["Company_Email"] = df["Username"] + "@company.com"
print(df)

# 4. Count Gmail users
gmail_count = (df['Domain'] == 'gmail.com').sum()
print('\nGmail cpunt',gmail_count)

# 5. Display Gmail users
gmail_users = df[df['Domain'] == 'gmail.com']
print('\nGmail users',gmail_users)


     # Exercise 4: Bank Loan Approval Dashboard 2
data = {
'Region':['Addis','Addis','Adama','Adama','Hawassa','Bahir Dar'],
'Loan_Type':['Personal','Mortgage','Personal','Mortgage','Personal','Mortgage'],
'Status':['Approved','Rejected','Approved','Approved','Rejected','Approved']
}

df = pd.DataFrame(data)

# 1. Create Count column
df['Count'] = 1

# 2. Create a pivot table showing: Region as rows.Loan_Type and Status as columns.
pivot = pd.pivot_table(df, index="Region", columns=["Loan_Type", "Status"], aggfunc="size")
pivot

# 3. Replace missing values
pivot = pivot.fillna(0)

print(pivot)

# 4. Total approved loans
approved = (df['Status'] == 'Approved').sum()
print("\nApproved Loans:", approved)

# 5. Region with highest approved loans
approved_region = (df[df['Status']=='Approved'].groupby('Region').size().idxmax())
print('\nApproved region:',approved_region)


#  Exercise5:Telecom Customer Usage Dashboard  3
data = {
    'Customer_ID':['C1','C1','C2','C2','C1','C3'],
    'Month':['Jan','Jan','Jan','Jan','Feb','Feb'],
    'Service':['Data','Voice','Data','Voice','Data','Voice'],
    'Usage_GB':[12,5,8,10,np.nan,15]
}

df = pd.DataFrame(data)

# 1. Missing values
print(df.isnull().sum())

# 2. Replace missing with average 
avg_usage = df['Usage_GB'].mean()  # Calculate average first
df['Usage_GB'] = df['Usage_GB'].fillna(avg_usage)  

# 3. Pivot table
pivot = pd.pivot_table(df,index='Customer_ID',columns=['Month','Service'],values='Usage_GB')
print(pivot)

# 4. Replace missing values
pivot = pivot.fillna(0)
print(pivot)

# 5. Customer with highest total usage
usage_total = df.groupby('Customer_ID')['Usage_GB'].sum().idxmax()
print('\nHighest total usage:',usage_total)

# 6. Average usage for each customer
avg_usage = df.groupby('Customer_ID')['Usage_GB'].mean()
print('\nAverage usage:',avg_usage)

# Exercise6:Product Code Cleaning and Analysis  2
data = {
    'Product_Code':['TV-2025-001','LAP-2025-017','PHN-2024-023','TAB-2025-011'],
    'Price':['45000','65000','32000','55000']
}
df = pd.DataFrame(data)

# 1. Convert Price to integer
df['Price'] = df['Price'].astype(int)

# 2. Split Product_Codeinto:Category,Year,Product_Number
df[['Category','Year','Product_Number']] = (df['Product_Code'].str.split('-', expand=True))

# 3. Average product price
avg_price = df['Price'].mean()
print("\nAverage Price:",avg_price)

# 4. Most expensive product
exp_product = df.loc[df['Price'].idxmax()]
print("\nMost expensive product:\n",exp_product)

# 5. Products released in 2025
products_2025 = df[df['Year']=='2025']
print("\nproduct release in 2025:",products_2025)

# 6. Total sales value
total_value = df['Price'].sum()
print("Total sales value:", total_value)

# Exercise7:University Student Information Cleaning  5
import pandas as pd

data = {
    'Student_ID':['S1','S2','S3','S3'],
    'Full_Name':['Abel Bekele',' Hana Alemu ','Meron Tadesse','Meron Tadesse'],
    'Department':['CS','IT',None,'IT'],
    'CGPA':[3.6,3.9,3.2,3.2]
}

df = pd.DataFrame(data)

# 1. Display dataset
print(df)

# 2. Missing values
print(df.isnull().sum())

# 3. Remove duplicates
df = df.drop_duplicates()

# 4. Remove spaces in Full_Name.
df['Full_Name'] = df['Full_Name'].str.strip()

# 5. Split names into First_Name and Last_Name
df[['First_Name','Last_Name']] = (df['Full_Name'].str.split(' ', expand=True))

# 6. Replace missing department with "Unknown"
df['Department'] = df['Department'].fillna('Unknown')

# 7. Student with highest CGPA
highest = df.loc[df['CGPA'].idxmax()]
print('\nHighest CGPA',highest)

# 8. Calculate average CGPA
avg_cgpa = df['CGPA'].mean()
print("\nAverage CGPA:", avg_cgpa)

# 9.Display students whose CGPA is above average.
above_avg = df[df['CGPA'] > avg_cgpa]
print('\nStudents above avg',above_avg)

# Exercise8:Human Resource Attendance Analysis 2
data = {
    'Customer_ID':['C001','C002','C003','C003'],
    'Full_Name':['Abebe Kebede',' Hana Alemu ','Meron Tadesse','Meron Tadesse'],
    'Address':['Bole Road, Addis Ababa, Bole, 03, H125','CMC Road, Addis Ababa, Yeka, 10, H201','Piassa, Addis Ababa, Arada, 01, H505','Piassa, Addis Ababa, Arada, 01, H505'],
    'Product':['Laptop','Phone','Laptop','Tablet'],
    'Amount':[45000,np.nan,32000,28000]
}

df = pd.DataFrame(data)
# 1. Create Count column
df['Count'] = 1


data = {
    'Employee_ID':['E1','E1','E1','E2','E2','E3','E3'],
    'Month':['Jan','Jan','Feb','Jan','Feb','Jan','Feb'],
    'Status':['Present','Absent','Present','Present','Present','Absent','Absent']
}

df = pd.DataFrame(data)

# 1. Create Count column
df['Count'] = 1
#df['Count'] = df.groupby('Employee_ID').size()

# 2. Pivot table
pivot = pd.pivot_table(df,index='Employee_ID',columns=['Month','Status'],values='Count',aggfunc='sum')

# 3. Replace missing values
pivot = pivot.fillna(0)
print(pivot)

# 4. Calculate total absences for each employee
absences = (df[df['Status']=='Absent'].groupby('Employee_ID').size())
print(absences)

# 5. Employee with highest absences
highest_absence = absences.idxmax()
print('\nHighest Absence:',highest_absence)

# 6. Calculate total attendance records for each employee
attendance = df.groupby('Employee_ID').size()
print('\nTotal attendance record',attendance)

# 7. Compute the absence percentage for each employee
absence_percent = (df.groupby('Employee_ID')['Status'].apply(lambda x: (x=='Absent').sum()/len(x)*100))
print('\nAbsence percentage',absence_percent)

# 8. Determine which employee has the best attendance rate
attendance_rate = 100 - absence_percent
best_attendance = attendance_rate.idxmax()
print("\nBest attendance:", best_attendance)



# Challenge Exercise: Customer Orders Analysis
data = {
     'Customer_ID':['C001','C002','C003','C003'],
     'Full_Name':['Abebe Kebede',' Hana Alemu ','Meron Tadesse','Meron Tadesse'],
     'Address':['Bole Road, Addis Ababa, Bole, 03, H125','CMC Road, Addis Ababa, Yeka, 10, H201','Piassa, Addis Ababa, Arada, 01, H505','Piassa, Addis Ababa, Arada, 01, H505'],
     'Product':['Laptop','Phone','Laptop','Tablet'],
     'Amount':[45000,np.nan,32000,28000]
}

df = pd.DataFrame(data)

# 1. Find missing values
df.isnull().sum()

# 2. Replace missing amount with average
avg_amount = df['Amount'].mean()
df['Amount'] = df['Amount'].fillna(avg_amount)
print(avg_amount)

# 3. Remove duplicate customers
df = df.drop_duplicates(subset='Customer_ID')
print(df)

# 4. Remove leading and trailing spaces from Full_Name
df['Full_Name'] = df['Full_Name'].str.strip()
print(df)

# 5. Split Full_Name into First_Name and Last_Name
df[['First_Name','Last_Name']] = (df['Full_Name'].str.split(' ', expand=True))

# 6. Split Address into Street, City, Subcity, Woreda, and House_No.
df[['Street','City','Subcity','Woreda','House_No']] = (df['Address'].str.split(',', expand=True))

# 7. Create a Count column
df['Count'] = 1

# 8. Pivot table
pivot = pd.pivot_table(df,index='Customer_ID',columns='Product',values='Count',aggfunc='sum')
print(pivot)

# 9. Find the customer who spent the most money
top_customer = df.loc[df['Amount'].idxmax()]
print('\nTop customer',top_customer)

# 10. Average purchase amount
avg_purchase = df['Amount'].mean()
print('\nAverage purchase:', avg_purchase)

# 11. Display customers whose purchases are above average
above_avg = df[df['Amount'] > avg_purchase]
print('\nCustomer above avg',above_avg)

# 12. Create a Full_Address column by combining the split address columns
df['Full_Address'] = (df['Street'] + ', ' +df['City'] + ', ' +df['Subcity'] + ', ' +df['Woreda'] + ', ' +df['House_No'])

# 13. Remove the intermediate address columns
df.drop(columns=['Street','City','Subcity','Woreda','House_No'],inplace=True)

# 14. Final cleaned dataset
print(df)


# In[ ]:





# In[ ]:





# In[ ]:




