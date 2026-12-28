import streamlit as st
from pathlib import Path
import pandas as pd, numpy as np
import matplotlib.pyplot as plt
import seaborn as sns
st.set_page_config(page_title="Income Recovery Lab",layout="wide")
st.title("📊 Income Recovery Lab")
st.caption("Income Recovery Lab | Retail analytics")
st.info("Why use it? Iterative Imputer / MICE estimates a missing numeric value from other features and repeats this process. Use it when numeric columns have useful relationships; it can be slower than median filling.")
up=st.file_uploader("Upload your CSV (optional)",type=["csv"])
@st.cache_data
def sample(): return pd.read_csv(Path(__file__).with_name("retail_customer_orders.csv"))
data=pd.read_csv(up) if up else sample()
if data.empty:
    st.error("The CSV contains no rows. Upload a non-empty dataset.")
    st.stop()
st.write("Business problem: Fill missing customer income using other numeric attributes.")
st.write("How it works: inspect data → apply the technique → review/export the result.")
st.dataframe(data.head(10),width="stretch")
from sklearn.impute import SimpleImputer
from sklearn.experimental import enable_iterative_imputer
from sklearn.impute import IterativeImputer
cols=data.select_dtypes(include=np.number).columns.tolist()
if not cols:
    st.error("The CSV must contain at least one numeric column.")
    st.stop()
target=st.selectbox("Numeric column to fill",cols,index=cols.index("AnnualIncome") if "AnnualIncome" in cols else 0)
others=st.multiselect("Other numeric predictors",[c for c in cols if c!=target],default=[c for c in cols if c!=target])
if not others:
    st.warning("Select at least one predictor for iterative imputation.")
if st.button("Compare median and iterative imputation", disabled=not others):
    x=data[[target]+others]
    a=SimpleImputer(strategy="median").fit_transform(x)
    b=IterativeImputer(max_iter=10,random_state=42).fit_transform(x)
    missing=x[target].isna().to_numpy()
    out=data.copy()
    out[target+"_median"]=x[target]; out[target+"_iterative"]=x[target]
    out.loc[missing,target+"_median"]=a[missing,0]
    out.loc[missing,target+"_iterative"]=b[missing,0]
    st.metric("Missing values filled",int(missing.sum()))
    st.dataframe(out.loc[missing].head(40))
    st.download_button("Download imputation results",out.to_csv(index=False).encode(),"imputation_results.csv")
