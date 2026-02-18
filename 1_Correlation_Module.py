
import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt

st.title("Correlation Analysis Module")

files = st.file_uploader("Upload Commodity CSVs (Date, Close)", type=["csv"], accept_multiple_files=True)

window = st.slider("Rolling Window (Days)", 20, 120, 60)

if files:
    merged = pd.DataFrame()
    
    for file in files:
        df = pd.read_csv(file)
        df['Date'] = pd.to_datetime(df['Date'])
        df = df.sort_values('Date')
        name = file.name.split('.')[0]
        merged[name] = df['Close'].values

    returns = merged.pct_change().dropna()

    # Static Correlation Heatmap
    st.subheader("Static Correlation Heatmap")
    corr_matrix = returns.corr()

    fig1 = plt.figure()
    plt.imshow(corr_matrix)
    plt.xticks(range(len(corr_matrix.columns)), corr_matrix.columns, rotation=45)
    plt.yticks(range(len(corr_matrix.columns)), corr_matrix.columns)
    plt.title("Correlation Matrix")
    plt.colorbar()
    st.pyplot(fig1)

    # Rolling Correlation Panel
    st.subheader("Rolling Correlation Panel (vs First Asset)")
    base_asset = returns.columns[0]

    for col in returns.columns[1:]:
        rolling_corr = returns[base_asset].rolling(window).corr(returns[col])

        fig2 = plt.figure()
        plt.plot(rolling_corr)
        plt.title(f"Rolling Correlation: {base_asset} vs {col}")
        st.pyplot(fig2)
