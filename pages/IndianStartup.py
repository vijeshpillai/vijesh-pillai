# Importing the modules
import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt

# Import the data through Pandas
df = pd.read_csv('data/startup_cleaned.csv')

# Data Cleaning 
st.set_page_config(layout='wide')

# Loding Investor Details
def load_investor_details(investor):
    st.title(investor)
    col1, col2 = st.columns(2)
    with col1:
        #biggest investments
        big_series = df[df['investors'].str.contains(investor)].groupby('startup')['amount'].sum().sort_values(ascending=False)
        st.subheader('Biggest Investment')
        st.dataframe(big_series)
        fig, ax = plt.subplots()
        ax.bar(big_series.index, big_series.values)
        st.pyplot(fig)
    with col2:
        # Load the recent 5 investments of the investor
        last5_df = df[df['investors'].str.contains(investor)].head()[['date' , 'startup', 'subvertical', 'city', 'round', 'amount']]
        st.subheader('Most Recent Investment')
        st.dataframe(last5_df)

        vertical_series = df[df['investors'].str.contains(investor)].groupby('subvertical')['amount'].sum()
        st.subheader('Sector Invested in')
        fig1, ax1 = plt.subplots()
        ax1.pie(vertical_series, labels = vertical_series.index, autopct='%0.01f%%')
        st.pyplot(fig1)



# Creating the Sidebar

# Sidebar Title
st.sidebar.title('Startup Funding Anlysis')

# Creating Select Options
option = st.sidebar.selectbox('Select One',['Overall Analysis','Startup','Investors'])

if option == 'Overall Analysis':
    st.title('Overall Analysis')
elif option == 'Startup':
    st.sidebar.selectbox('Select Startup',sorted(df['startup'].unique().tolist()))
    btn1 = st.sidebar.button('Find Startup Details') # A acrion Button for Startup Details
    st.title('Startup Analysis')
else:
    selected_investor = st.sidebar.selectbox('Select Investors',sorted(set(df['investors'].str.split(',').sum())))
    btn2 = st.sidebar.button('Find Investors Details') # A action Button for Investors Details
    if btn2:
        load_investor_details(selected_investor)




