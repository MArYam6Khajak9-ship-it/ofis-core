"""
Data generation and management for OFIS‑Core.

This module contains utilities for generating synthetic production data and
managing case datasets used in the validation lab. Since v1 uses only
synthetic data, the functions here create reproducible toy examples that
simulate oilfield production, downtime, and operational parameters.
"""

from .synthetic_data import generate_synthetic_cases, generate_production_data

__all__ = ["generate_synthetic_cases", "generate_production_data"]