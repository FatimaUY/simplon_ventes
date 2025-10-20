import plotly.express as px
import pandas as pd

données = pd.read_csv('https://docs.google.com/spreadsheets/d/e/2PACX-1vSC4KusfFzvOsr8WJRgozzsCxrELW4G4PopUkiDbvrrV2lg0S19-zeryp02MC9WYSVBuzGCUtn8ucZW/pub?output=csv')

figure = px.pie(données, values='qte', names='region', title='quantité vendue par région')

figure.write_html('ventes-par-region.html')

print('ventes-par-région.html généré avec succès !')


# Ventes par produit

figure_produit = px.pie(données, values='qte', names='produit', title='Quantité vendue par produit')

figure_produit.write_html('ventes-par-produit.html')

print('ventes-par-produit.html généré avec succès !')

# Chiffre d'affaires par produit

données['chiffre_affaire'] = données['qte'] * données['prix']

figure_chiffreAF = px.pie(données,values='chiffre_affaire',names='produit',title="Chiffre d'affaires par produit")

figure_chiffreAF.write_html('chiffreAF-par-produit.html')

print('chiffreAF-par-produit.html généré avec succès !')
