# Projet : Reconstruction & Analyse Géométrie Discrète

## 📖 Contexte
Ce projet illustre l’utilisation de la **géométrie discrète** pour reconstruire un objet 3D à partir d’une **simple photo**.  
On passe par plusieurs étapes :  
1. **Estimation de profondeur** (MiDaS)  
2. **Conversion en nuage de points**  
3. **Reconstruction de surface (maillage)** via Poisson  
4. **Simplification** du maillage en préservant les plis (arêtes vives)  
5. **Analyse géométrique** (courbure discrète, arêtes vives)  

---

## ⚙️ Installation

### Prérequis
- Python ≥ 3.8  
- GPU CUDA recommandé (mais possible en CPU, plus lent)

### Installation des dépendances
```bash
git clone https://github.com/Starkillere/GeomDisc
cd geom_discrete_project
pip install -r requirements.txt
# GeomDisc
