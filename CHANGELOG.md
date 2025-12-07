# Changelog

Tous les changements notables de ce projet seront documentés dans ce fichier.

Le format est basé sur [Keep a Changelog](https://keepachangelog.com/fr/1.0.0/),
et ce projet adhère au [Semantic Versioning](https://semver.org/spec/v2.0.0.html).

## [Unreleased]

### À venir
- Interface web Streamlit
- Support PCI-DSS
- API REST
- Notifications par email

## [1.0.0] - 2024-12-07

###  Version Initiale

Premier release public du Compliance Automation Tool - Un POC d'outil d'aide à la conformité et à l'analyse de risques.

###  Fonctionnalités Ajoutées

#### Matrice de Conformité
- Gestion multi-frameworks (GDPR, ISO27001, NIST, etc.)
- Suivi des contrôles avec statuts
- Gestion des échéances et responsables
- Calcul automatique du taux de conformité
- Détection des contrôles en retard
- Export Excel avec mise en forme
- Export JSON pour intégrations

#### Analyse de Risques
- Évaluation quantitative (probabilité × impact)
- Calcul de scores inhérents et résiduels
- Gestion des actions de mitigation
- Classification par catégorie (Cyber, Compliance, etc.)
- Matrice de risques visuelle (heatmap)
- Identification des top risques
- Calcul de l'exposition totale
- Export Excel et JSON

#### Visualisations
- Matrices de risques colorées (heatmap)
- Export PNG haute résolution
- Graphiques personnalisables

#### Documentation
- README complet
- Guide de démarrage rapide
- Exemples d'utilisation
- Tests unitaires
- Documentation du code (docstrings)

###  Documentation

- Guide d'installation complet
- Tutoriel de démarrage rapide
- Exemples de code fonctionnels
- Guide de contribution
- Documentation API avec docstrings Google style

###  Tests

- Tests unitaires pour ComplianceMatrix
- Coverage > 80%
- Framework pytest
- Tests d'intégration

###  Technique

- Python 3.8+
- Pandas pour la manipulation de données
- Matplotlib pour les visualisations
- Openpyxl pour les exports Excel
- Type hints complets
- Code formaté avec Black

###  Distribution

- Package installable avec pip
- Setup.py configuré
- Requirements.txt
- Structure modulaire propre

---

## Guide de Versioning

### Format de Version: MAJOR.MINOR.PATCH

- **MAJOR**: Changements incompatibles de l'API
- **MINOR**: Nouvelles fonctionnalités compatibles
- **PATCH**: Corrections de bugs compatibles

### Types de Changements

- `Added` (Ajouté) : Nouvelles fonctionnalités
- `Changed` (Modifié) : Changements dans les fonctionnalités existantes
- `Deprecated` (Déprécié) : Fonctionnalités bientôt supprimées
- `Removed` (Supprimé) : Fonctionnalités supprimées
- `Fixed` (Corrigé) : Corrections de bugs
- `Security` (Sécurité) : Corrections de vulnérabilités

---

## Template pour Futures Versions

```markdown
## [X.Y.Z] - YYYY-MM-DD

### Added
- Nouvelle fonctionnalité X
- Support du framework Y

### Changed
- Amélioration de la performance de Z
- Refonte de l'interface de A

### Deprecated
- La fonction X sera supprimée en version Y.Z

### Removed
- Suppression de la fonction X (dépréciée depuis v1.0)

### Fixed
- Correction du bug #123 dans le calcul des risques
- Fix de l'export Excel sur Windows

### Security
- Correction de la vulnérabilité CVE-XXXX
```

---

## Liens

- [Code Source](https://github.com/tsubasa1123/compliance-automation)
- [Issues](https://github.com/tsubasa1123/compliance-automation/issues)
- [Releases](https://github.com/tsubasa1123/compliance-automation/releases)