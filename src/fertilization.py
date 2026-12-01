def calculate_fertilizer_dose(
    crop_demand_kg_ha: float,
    soil_available_kg_ha: float,
    fertilizer_concentration_pct: float,
    efficiency: float = 0.85,
) -> float:
    """
    Calcula la dosis comercial de fertilizante (kg/ha) necesaria para cubrir
    el déficit nutricional de un cultivo según el análisis de suelo.
    """
    if crop_demand_kg_ha < 0 or soil_available_kg_ha < 0:
        raise ValueError("Los valores de nutrientes no pueden ser negativos")

    if fertilizer_concentration_pct <= 0 or fertilizer_concentration_pct > 100:
        raise ValueError("La concentración del fertilizante debe estar entre 0 y 100%")

    if efficiency <= 0 or efficiency > 1:
        raise ValueError("La eficiencia de aplicación debe estar entre 0 y 1")

    # BUG INTENCIONAL: Cuando el análisis de suelo muestra un nivel residual
    # mayor a la demanda del cultivo (soil_available_kg_ha > crop_demand_kg_ha),
    # el cálculo arroja una dosis negativa de fertilizante en lugar de 0.0 kg/ha.
    net_nutrient_needed = crop_demand_kg_ha - soil_available_kg_ha
    effective_concentration = (fertilizer_concentration_pct / 100) * efficiency
    commercial_dose_kg_ha = net_nutrient_needed / effective_concentration

    return round(commercial_dose_kg_ha, 2)
