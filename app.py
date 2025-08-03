import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt

st.set_page_config(layout="wide",page_title="Startup_Analysis")
def load_overall_analys():
    st.title("Overall Analysis")
    
    #total invest amount
    total=round(df["amount"].sum())
    max_funding=df.groupby("startup")["amount"].sum().sort_values(ascending=False).head(1).values[0]
    avg_funding=df.groupby("startup")["amount"].sum().mean()
    n_startup=df["startup"].nunique()
    
    col1,col2,col3,col4=st.columns(4)
    with col1:    
        st.metric("Total",str(total) + ' cr')
    with col2:
        st.metric("Max",str(round(max_funding)) + ' cr')
    with col3:
        st.metric("Avg",str(round(avg_funding))+' cr')
    with col4:
        st.metric("Funded Startup",n_startup)
    
    st.header("MOM Graphs")
    tem_df=df.groupby(['year',"month"])["amount"].sum().reset_index()
    tem_df["x_axis"]=tem_df["month"].astype("str")+"-"+ tem_df["year"].astype("str")
    fig4, ax4 = plt.subplots()
    ax4.plot(tem_df["x_axis"],tem_df["amount"])
    st.pyplot(fig4)

def load_inv_detal(inv):
    st.title(inv)
    # load recent 5 invesment of the invester
    last5_df=df[df['investors'].str.contains(inv)].head(5)[["date","startup","vertical","city","round","amount"]]
    st.subheader("Most Recent Invesment")
    st.dataframe(last5_df)
    
    # biggest invesment
    big_se=df[df['investors'].str.contains(inv)].groupby("startup")["amount"].sum().sort_values(ascending=False).head()
    st.subheader("biggest Invesment")
    fig, ax = plt.subplots()
    ax.bar(big_se.index,big_se.values)
    st.pyplot(fig)
    
    # invest in sector
    vertical_ser=df[df['investors'].str.contains(inv)].groupby("vertical")["amount"].sum()
    st.subheader("Sector invest in")
    fig1, ax1 = plt.subplots()
    ax1.pie(vertical_ser,labels=vertical_ser.index,autopct="%0.01f%%")
    st.pyplot(fig1)
    
    # invest in city
    city=df[df['investors'].str.contains(inv)].groupby("city")["amount"].sum()
    st.subheader("city invest in") 
    fig2, ax2 = plt.subplots()
    ax2.pie(city,labels=city.index,autopct="%0.01f%%")
    st.pyplot(fig2)
    
    # yearly invest
    yeay_ser=df[df['investors'].str.contains(inv)].groupby("year")["amount"].sum()
    st.subheader("yearly invest in") 
    fig3, ax3 = plt.subplots()
    ax3.plot(yeay_ser.index,yeay_ser.values)
    st.pyplot(fig3)
    
    
df=pd.read_csv("funding01.csv")
st.sidebar.title("Stratup Funding Analysis")
option=st.sidebar.selectbox("Select Box",["Overall Analysis","Startup","Investor"])
if option=="Overall Analysis":
    btn=st.sidebar.button("Show Overall Anays")
    if btn:
        load_overall_analys()
    
elif option=="Startup":
    st.sidebar.selectbox("Select Startup",sorted(df["startup"].unique().tolist()))
    bt1=st.sidebar.button("Find startup Detail")
    st.title("Startup Analysis")
else:
    select_inv=st.sidebar.selectbox("Select Investor",sorted(set(df['investors'].str.split(",").sum())))
    bt2=st.sidebar.button("Find Investor Detail")
    if bt2:
        load_inv_detal(select_inv)
    