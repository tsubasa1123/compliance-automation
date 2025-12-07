#  Compliance Automation Tool

**Outil d'aide à la conformité et à l'analyse de risques**

[![Python Version](https://img.shields.io/badge/python-3.8%2B-blue)](https://www.python.org/)
[![License](https://img.shields.io/badge/license-MIT-green)](LICENSE)
[![Code style: black](https://img.shields.io/badge/code%20style-black-000000.svg)](https://github.com/psf/black)

Un POC (Proof of Concept) d'outil Python pour gérer la conformité réglementaire et analyser les risques cybersécurité. Conçu pour les RSSI, DPO et responsables de la conformité.

##  Fonctionnalités

###  Matrice de Conformité
- Suivi multi-frameworks (GDPR, ISO27001, NIST, SOC2, etc.)
- Tableau de bord de conformité en temps réel
- Gestion des échéances et responsables
- Export Excel avec mise en forme automatique
- Alertes sur les contrôles en retard

###  Analyse de Risques
- Évaluation quantitative (probabilité × impact)
- Matrice de risques visuelle (heatmap)
- Risques inhérents vs résiduels
- Plan de mitigation intégré
- Rapports d'exposition au risque

###  Visualisations
- Matrices de risques colorées
- Graphiques de distribution
- Tableaux de bord interactifs
- Export PNG/PDF haute résolution

##  Installation

### Prérequis
- Python 3.8 ou supérieur
- pip

### Installation rapide

```bash
# Cloner le dépôt
git clone https://github.com/tsubasa1123/compliance-automation.git 
cd compliance-automation

# Créer un environnement virtuel (recommandé)
python -m venv venv
source venv/bin/activate  # Linux/Mac
# ou
venv\Scripts\activate  # Windows

# Installer les dépendances
pip install -r requirements.txt
```

##  Guide d'utilisation

### 1. Matrice de Conformité

```python
from src.compliance_matrix import ComplianceMatrix, ControlStatus

# Créer une matrice
matrix = ComplianceMatrix("Conformité 2024")

# Ajouter des contrôles
matrix.add_control(
    control_id="GDPR-ART32",
    description="Sécurité du traitement des données",
    framework="GDPR",
    status=ControlStatus.IN_PROGRESS,
    owner="RSSI",
    due_date="2024-12-31"
)

# Calculer le taux de conformité
rate = matrix.get_compliance_rate("GDPR")
print(f"Conformité GDPR: {rate:.1f}%")

# Export Excel
matrix.export_to_excel("conformite_2024.xlsx")
```

### 2. Analyse de Risques

```python
from src.risk_analysis import RiskAnalyzer, Risk, RiskCategory

# Créer un analyseur
analyzer = RiskAnalyzer("Mon Entreprise")

# Créer un risque
risk = Risk(
    risk_id="RISK-001",
    name="Ransomware",
    description="Risque d'attaque par ransomware",
    category=RiskCategory.CYBER,
    probability=4,  # 1-5
    impact=5,       # 1-5
    owner="RSSI"
)

# Ajouter des mitigations
risk.add_mitigation(
    action="Déployer solution EDR",
    status="En cours",
    due_date="2024-12-31",
    responsible="Équipe Sécurité"
)

# Définir le risque résiduel
risk.set_residual_risk(probability=2, impact=4)

# Ajouter à l'analyse
analyzer.add_risk(risk)

# Générer la matrice visuelle
analyzer.generate_risk_matrix(save_path="risk_matrix.png")

# Export Excel
analyzer.export_to_excel("analyse_risques.xlsx")
```

### 3. Exemples Complets

Consultez le dossier `examples/` pour des cas d'usage détaillés :
- `example_matrix.py` : Gestion complète d'une matrice GDPR
- `example_risk_analysis.py` : Analyse de risques cyber

##  Exemples de Résultats

### Matrice de Conformité
```
┌─────────────┬──────────────┬───────────┬──────────┐
│ Framework   │ Contrôles    │ Conformité│ En retard│
├─────────────┼──────────────┼───────────┼──────────┤
│ GDPR        │ 28           │ 85.7%     │ 3        │
│ ISO27001    │ 114          │ 72.4%     │ 12       │
│ NIST        │ 45           │ 91.1%     │ 1        │
└─────────────┴──────────────┴───────────┴──────────┘
```

### Matrice de Risques
![Risk Matrix](docs/images/risk_matrix_example.png)

##  Architecture

```
src/
├── compliance_matrix.py    # Gestion de la conformité
├── risk_analysis.py        # Analyse de risques
└── utils.py               # Utilitaires communs

data/
├── frameworks/            # Référentiels (JSON)
└── templates/            # Templates de documents

tests/
├── test_matrix.py        # Tests unitaires matrice
└── test_risk.py         # Tests unitaires risques
```

##  Tests

```bash
# Lancer tous les tests
pytest

# Avec couverture
pytest --cov=src --cov-report=html

# Tests spécifiques
pytest tests/test_matrix.py -v
```

##  Contribution

Les contributions sont les bienvenues ! 

1. Forkez le projet
2. Créez une branche (`git checkout -b feature/AmazingFeature`)
3. Committez vos changements (`git commit -m 'Add AmazingFeature'`)
4. Pushez vers la branche (`git push origin feature/AmazingFeature`)
5. Ouvrez une Pull Request

### Standards de Code
- Format: Black
- Linting: Flake8
- Type hints: mypy
- Docstrings: Google style

##  Roadmap

- [ ] Interface web (Flask/Streamlit)
- [ ] API REST
- [ ] Intégration avec outils GRC existants
- [ ] Machine learning pour prédiction de risques
- [ ] Support de nouveaux frameworks (PCI-DSS, HIPAA)
- [ ] Notifications automatiques (email, Slack)
- [ ] Authentification et multi-tenancy

##  Licence

Ce projet est sous licence MIT. Voir le fichier (LICENSE) pour plus de détails.

##  Auteur


- GitHub: tsubasa1123 (https://github.com/tsubasa1123)
- LinkedIn: Kennedy NGOKIA (https://linkedin.com/in/kennedy-ngokia/)

##  Remerciements

- Communauté Python
- Frameworks de conformité open source
- Contributeurs du projet

##  Support

Pour toute question ou problème :
- Ouvrir une [issue](https://github.com/tsubasa1123/compliance-automation/issues)


**⭐ Si ce projet vous a été utile, n'hésitez pas à lui donner une étoile !**