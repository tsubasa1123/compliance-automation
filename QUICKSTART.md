#  Guide de Démarrage Rapide

Ce guide vous permettra d'utiliser l'outil en 5 minutes.

##  Installation Express

```bash
# 1. Cloner le projet
git clone https://github.com/tsubasa1123/compliance-automation.git
cd compliance-automation

# 2. Créer l'environnement virtuel
python -m venv venv
source venv/bin/activate  # Linux/Mac
# OU
venv\Scripts\activate  # Windows

# 3. Installer les dépendances
pip install -r requirements.txt
```

##  Premier Exemple : Matrice GDPR

Créez un fichier `mon_premier_test.py` :

```python
from src.compliance_matrix import ComplianceMatrix, ControlStatus

# Créer une matrice
matrix = ComplianceMatrix("Ma Conformité GDPR")

# Ajouter des contrôles
matrix.add_control(
    "GDPR-ART32",
    "Sécurité du traitement",
    "GDPR",
    ControlStatus.IN_PROGRESS,
    owner="RSSI"
)

matrix.add_control(
    "GDPR-ART5",
    "Minimisation des données",
    "GDPR",
    ControlStatus.IMPLEMENTED,
    owner="DPO"
)

# Afficher le taux de conformité
print(f"Taux de conformité: {matrix.get_compliance_rate():.1f}%")

# Exporter
matrix.export_to_excel("ma_matrice.xlsx")
print(" Fichier créé : ma_matrice.xlsx")
```

Lancez-le :
```bash
python mon_premier_test.py
```

##  Deuxième Exemple : Analyse de Risques

Créez `mon_analyse_risques.py` :

```python
from src.risk_analysis import RiskAnalyzer, Risk, RiskCategory

# Créer l'analyseur
analyzer = RiskAnalyzer("Mon Entreprise")

# Créer un risque
risk = Risk(
    risk_id="RISK-001",
    name="Ransomware",
    description="Risque d'attaque par ransomware",
    category=RiskCategory.CYBER,
    probability=4,  # 1 (faible) à 5 (élevé)
    impact=5        # 1 (faible) à 5 (critique)
)

# Ajouter une action de mitigation
risk.add_mitigation(
    action="Déployer EDR sur tous les postes",
    status="En cours"
)

# Définir le risque résiduel après mitigation
risk.set_residual_risk(probability=2, impact=4)

# Ajouter à l'analyse
analyzer.add_risk(risk)

# Afficher les résultats
print(f"Score de risque inhérent: {risk.inherent_score}")
print(f"Score de risque résiduel: {risk.residual_score}")
print(f"Niveau: {risk.inherent_level.label}")

# Générer la matrice visuelle
analyzer.generate_risk_matrix(save_path="matrice_risques.png")
print(" Fichier créé : matrice_risques.png")

# Exporter vers Excel
analyzer.export_to_excel("analyse_risques.xlsx")
print(" Fichier créé : analyse_risques.xlsx")
```

Lancez-le :
```bash
python mon_analyse_risques.py
```

##  Exemple Complet

Lancez la démonstration complète fournie :

```bash
python examples/example_complete.py
```

Cela génère :
-  `demo_matrice_conformite.xlsx` - Matrice Excel complète
-  `demo_analyse_risques.xlsx` - Registre des risques
-  `demo_risk_matrix_inherent.png` - Matrice des risques bruts
-  `demo_risk_matrix_residual.png` - Matrice des risques après mitigation

##  Comprendre les Résultats

### Matrice de Conformité Excel

Le fichier Excel contient :
- **Matrice Complète** : Tous les contrôles avec statuts
- **Par Framework** : Une feuille par référentiel (GDPR, ISO27001...)
- **Synthèse** : Vue d'ensemble avec taux de conformité

### Analyse de Risques Excel

Le fichier contient :
- **Registre des Risques** : Liste complète avec scores
- **Top 20 Risques** : Les risques les plus critiques
- **Synthèse** : Métriques clés et exposition totale

### Matrice de Risques PNG

La heatmap visuelle montre :
- **Axe X** : Probabilité (1 = rare, 5 = quasi certain)
- **Axe Y** : Impact (1 = négligeable, 5 = catastrophique)
- **Couleur** : Rouge (critique) → Jaune (moyen) → Vert (faible)
- **Chiffres** : Nombre de risques dans chaque case

##  Personnalisation Rapide

### Ajouter vos propres frameworks

```python
# Ajouter des contrôles NIST
matrix.add_control(
    "NIST-AC-1",
    "Politique de contrôle d'accès",
    "NIST-800-53",
    ControlStatus.IN_PROGRESS
)
```

### Catégories de risques disponibles

```python
from src.risk_analysis import RiskCategory

RiskCategory.CYBER          # Cybersécurité
RiskCategory.COMPLIANCE     # Conformité réglementaire
RiskCategory.OPERATIONAL    # Opérationnel
RiskCategory.FINANCIAL      # Financier
RiskCategory.REPUTATIONAL   # Réputation
RiskCategory.STRATEGIC      # Stratégique
```

### Niveaux de statut

```python
from src.compliance_matrix import ControlStatus

ControlStatus.NOT_STARTED      # Non démarré
ControlStatus.IN_PROGRESS      # En cours
ControlStatus.IMPLEMENTED      # Implémenté
ControlStatus.VERIFIED         # Vérifié
ControlStatus.NON_COMPLIANT    # Non conforme
```

##  Prochaines Étapes

1. **Explorez la documentation** : Consultez [README.md](README.md)
2. **Regardez les exemples** : Dossier `examples/`
3. **Lancez les tests** : `pytest tests/`
4. **Personnalisez** : Adaptez à vos besoins

##  Questions Fréquentes

### Comment ajouter des échéances ?

```python
from datetime import datetime, timedelta

matrix.add_control(
    "CTRL-001",
    "Description",
    "GDPR",
    due_date=(datetime.now() + timedelta(days=30)).isoformat()
)
```

### Comment suivre les contrôles en retard ?

```python
overdue = matrix.get_overdue_controls()
print(f"Contrôles en retard : {len(overdue)}")
for ctrl in overdue:
    print(f"- {ctrl['id']}: {ctrl['description']}")
```

### Comment calculer la réduction de risque ?

```python
inherent = analyzer.calculate_risk_exposure(use_residual=False)
residual = analyzer.calculate_risk_exposure(use_residual=True)
reduction = ((inherent - residual) / inherent) * 100
print(f"Réduction du risque: {reduction:.1f}%")
```

##  Problèmes Courants

### "ModuleNotFoundError: No module named 'openpyxl'"
```bash
pip install openpyxl
```

### "ModuleNotFoundError: No module named 'src'"
```bash
# Ajoutez au début de votre script :
import sys
sys.path.insert(0, 'src')
```

### Les graphiques ne s'affichent pas
```bash
pip install matplotlib
```

##  Astuces

### Export JSON pour intégration

```python
# Exporter en JSON pour API/webhooks
json_data = matrix.to_json()
# Utiliser avec requests, webhooks, etc.
```

### Batch processing

```python
# Ajouter plusieurs contrôles rapidement
controls = [
    ("CTRL-1", "Description 1", "GDPR"),
    ("CTRL-2", "Description 2", "ISO27001"),
]

for ctrl_id, desc, framework in controls:
    matrix.add_control(ctrl_id, desc, framework)
```

### Top risques

```python
# Obtenir les 10 risques les plus critiques
top_risks = analyzer.get_top_risks(10)
for risk in top_risks:
    print(f"{risk.name}: {risk.inherent_score}")
```

##  Besoin d'Aide ?

-  Documentation complète : [README.md](README.md)
-  Signaler un bug : [Issues GitHub](https://github.com/tsubasa1123/compliance-automation/issues)
- 💬 Questions : Ouvrez une discussion sur GitHub

---

** Vous êtes prêt ! Bon usage de l'outil !**