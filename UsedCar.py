#!/usr/bin/env python
# coding: utf-8

# In[7]:


from mpl_toolkits.mplot3d import Axes3D
from sklearn.preprocessing import StandardScaler
import matplotlib.pyplot as plt 
import seaborn as sns
import numpy as np 
import os 
import pandas as pd 


# In[8]:


nRowsRead = 1000 
df = pd.read_csv("C:\\Users\\Dell\\Downloads\\CAR DETAILS FROM CAR DEKHO.csv")

df.dataframeName = 'car data.csv'
nRow, nCol = df.shape
print(f'There are {nRow} rows and {nCol} columns')


# In[9]:


df.head(5)


# In[10]:


plt.figure(figsize=(9,5))
sns.histplot(df["selling_price"],bins=40,kde=True)
plt.title("Distribution of used car selling prices")
plt.xlabel('Selling price')
plt.ylabel('Distribution')
plt.show()


# In[11]:


plt.figure(figsize=(10,5))
sns.boxplot(data=df[["selling_price","km_driven","year"]],orient="h")
plt.title("Boxplot analysis")
plt.xlabel('Different units')
plt.show()


# In[12]:


df2=pd.read_csv("C:\\Users\\Dell\\Downloads\\archive (1)\\Car details v3.csv")
df2.head()


# In[13]:


df3=pd.read_csv("C:\\Users\\Dell\\Downloads\\archive (1)\\car details v4.csv")
df3.head()


# In[14]:


df4=pd.read_csv("C:\\Users\\Dell\\Downloads\\archive (1)\\car data.csv")
df4.head()


# 

# In[ ]:




