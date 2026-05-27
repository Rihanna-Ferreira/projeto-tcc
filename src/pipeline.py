
import pandas as pd
import os
import matplotlib.pyplot as plt
import seaborn as sns
import folium

BASE = os.path.dirname(os.path.dirname(__file__))

def load_data():
    path = os.path.join(BASE, "data/raw/criminalidade.csv")
    return pd.read_csv(path)

def preprocess(df):
    df['data'] = pd.to_datetime(df['data'])
    df['ano'] = df['data'].dt.year
    df['mes'] = df['data'].dt.month
    return df

def eda(df):
    os.makedirs(os.path.join(BASE, "outputs/charts"), exist_ok=True)

    plt.figure()
    sns.countplot(data=df, x='tipo_crime')
    plt.xticks(rotation=45)
    plt.tight_layout()
    plt.savefig(os.path.join(BASE, "outputs/charts/crimes_tipo.png"))

def create_map(df):
    m = folium.Map(location=[-23.55, -46.63], zoom_start=11)
    sample = df.sample(300)

    for _, row in sample.iterrows():
        folium.CircleMarker(
            location=[row['lat'], row['lon']],
            radius=3,
            fill=True
        ).add_to(m)

    m.save(os.path.join(BASE, "outputs/maps/mapa.html"))

def run():
    df = load_data()
    df = preprocess(df)
    eda(df)
    create_map(df)
    print("Pipeline executado com sucesso!")

if __name__ == "__main__":
    run()
