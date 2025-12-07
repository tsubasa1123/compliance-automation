"""
Compliance Automation Tool
Outil d'aide à la conformité et à l'analyse de risques
"""

__version__ = "1.0.0"
__author__ = "Votre Nom"

from .compliance_matrix import ComplianceMatrix, ControlStatus
from .risk_analysis import RiskAnalyzer, Risk, RiskCategory, RiskLevel

__all__ = [
    'ComplianceMatrix',
    'ControlStatus',
    'RiskAnalyzer',
    'Risk',
    'RiskCategory',
    'RiskLevel'
]