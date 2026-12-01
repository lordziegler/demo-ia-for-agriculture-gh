import unittest

from src.fertilization import calculate_fertilizer_dose


class TestFertilization(unittest.TestCase):
    def test_nitrogen_dose_potato_urea(self):
        # Papa requiere 150 kg/ha de N; suelo aporta 50 kg/ha -> déficit de 100 kg/ha
        # Urea (46% N) con eficiencia del 85% -> 100 / (0.46 * 0.85) = 255.75 kg/ha
        dose = calculate_fertilizer_dose(
            crop_demand_kg_ha=150.0,
            soil_available_kg_ha=50.0,
            fertilizer_concentration_pct=46.0,
            efficiency=0.85,
        )
        self.assertEqual(dose, 255.75)

    def test_invalid_concentration_raises_error(self):
        with self.assertRaises(ValueError):
            calculate_fertilizer_dose(120.0, 30.0, 0.0)

    def test_excess_soil_nutrients_returns_zero(self):
        # Demanda 100 kg/ha, suelo aporta 120 kg/ha -> exceso, debe retornar 0.0
        dose = calculate_fertilizer_dose(
            crop_demand_kg_ha=100.0,
            soil_available_kg_ha=120.0,
            fertilizer_concentration_pct=46.0,
            efficiency=0.85,
        )
        self.assertEqual(dose, 0.0)


if __name__ == "__main__":
    unittest.main()
