import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

building_consumption = pd.read_csv('static/data/2016_Building_Energy_Benchmarking.csv')

#on regarde l'en tete et comment sont defini les 5premire ligne
print('\n'*3)
print('*'*50)
print('# 1.1 Une analyse descriptive des données')
print('*'*50)
print(building_consumption.head(3))

#description des colonnes
print('\n'*3)
print('*'*50)
print('# 1.2 Description des colonnes')
print('*'*50)
les_colonnes = building_consumption.columns
print(les_colonnes)

# On regarde le nombre de valeurs manquantes par colonne ainsi que leur type 
#description des colonnes
print('\n'*3)
print('*'*50)
print('# 1.3 Apercu générale et detection des valeurs manquante')
print('*'*50)
print(building_consumption.info())
print('\n')
print(building_consumption.describe())


# On regarde le nombre de valeurs manquantes par colonne ainsi que leur type 
#description des colonnes
print('\n'*3)
print('*'*50)
print('# 1.4 Identifier les colonnes avec des valeurs manquantes ou constantes')
print('*'*50)
print(building_consumption['BuildingType'].value_counts())
print(f"\nTotal : {len(building_consumption)} bâtiments \n")
#graphgique pour montrer les datas de Building Type
sns.displot(building_consumption['BuildingType'])
plt.title('Valeur BuildingType')
plt.show()


#Ressortir les valeurs peu cohérentes
print('\n'*3)
print('*'*50)
print('# 1.5 Ressortir les valeurs peu cohérentes')
print('*'*50)
sns.boxplot(data = building_consumption, y='BuildingType', x='Outlier')
plt.show()

#On filtre les batiments non résidentiel
df = building_consumption[building_consumption['BuildingType'] == 'NonResidential' ]

from sklearn.preprocessing import LabelEncoder
# On encode les variables catégorielles
le = LabelEncoder()
df['PrimaryPropertyType'] = le.fit_transform(df['PrimaryPropertyType'])
df['Neighborhood'] = le.fit_transform(df['Neighborhood'])
# On encode la variable cible
df['Outlier'] = le.fit_transform(df['Outlier'])     
# On affiche les 5 premières lignes du dataframe    
print('\n'*3)
print('*'*50)
print('# 1.6 Encodage des variables catégorielles')
print('*'*50)
print(df.head(5))