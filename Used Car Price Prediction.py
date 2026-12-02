#!/usr/bin/env python
# coding: utf-8

# # Step1- Understand the problem
# | Question | Answer |
# |--- | ---|
# | Target | **selling_price** - resale price of a used car(Indian Rupees) |
# | Task | **Regression**- the answers is a numerical value |
# | Features | brand,year,fuel,km_driven,transmission |
# | Measures | **MAE** (average prediction error),**RMSE** and **R² Score** |
# | User | Used car buyers,sellers and dealers who want to estimate a fair resale price |

# ## Step 2- Import The Libraries

# In[1]:


import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns
import re
sns.set_style("whitegrid")


# # Step 3-Load the Dataset

# In[2]:


df=pd.read_csv("C:\\Users\\Dell\\Downloads\\archive (1)\\Car details v3.csv")
df.head()


# # Step 4-Explore The Dataset

# In[3]:


df.info()
print("\nMising values:\n",df.isnull().sum())
print("\nDuplicate rows:",df.duplicated().sum())
df.describe()


# In[4]:


plt.figure(figsize=(8,5))
plt.hist(df["selling_price"],bins=30)
plt.title("Distribution Of used car price")
plt.xlabel("Selling Price")
plt.ylabel("Frequency")
plt.show()


# In[5]:


plt.figure(figsize=(8,5))
plt.boxplot(x=df["selling_price"])
plt.title("Boxplot of selling price")
plt.xlabel("Selling Price")
plt.show()


# In[6]:


plt.figure(figsize=(8,5))
plt.scatter(df["year"],df["selling_price"])
plt.title("year vs selling price")
plt.xlabel("manufacturing year")
plt.ylabel("Selling price")
plt.show()


# In[7]:


plt.figure(figsize=(8,5))
numeric_df=df.select_dtypes(include=["number"])
sns.heatmap(numeric_df.corr(),annot=True,cmap="coolwarm")
plt.title("Correlation Heatmap")
plt.show()


# # Step 5-Clean The Data

# In[8]:


df=df.drop_duplicates()
print(df.shape)


# # Step 6 -Turn-Text-Columns-into-Numbers(one-hot-encoding)

# In[9]:


df_encoded=pd.get_dummies(df,drop_first=True,dtype=int)
df_encoded.head()


# In[ ]:




