"""Offline regressions against the audited Wave 2 examples and disputed claims."""
import json
from pathlib import Path
import subprocess
import sys
import unittest

from models import fiscal_jobs_model as fiscal
from models import households_model as homes
from models import power_model as power
from models import water_model as water

ROOT = Path(__file__).resolve().parents[1]


class PowerWaterTests(unittest.TestCase):
    def test_full_sweep_energy_vs_peak(self):
        rows = power.results()["hypothetical_loads"]
        keys = {(r["rated_IT_MW"], r["PUE"], r["utilization"], r["peak_coincidence"]) for r in rows}
        self.assertEqual(len(keys), 126)
        for r in rows:
            self.assertAlmostEqual(r["annual_facility_MWh"],
                                   r["facility_peak_MW"] * r["utilization"] * 8760, places=5)
        case = power.load(100, .75, 1.4, .85)
        self.assertEqual(case["facility_peak_MW"], 140)
        self.assertEqual(case["coincident_MW"], 119)
        self.assertEqual(case["annual_facility_MWh"], 919800)
        self.assertEqual(case["alert_balance_MW_if_all_grid_no_new_supply"], -235)

    def test_hub_is_already_facility_power(self):
        for cf, gap in ((.18, 2910), (.22, 2890)):
            r = power.solar(cf)
            self.assertEqual(r["flat_demand_TWh_year"], 26.28)
            self.assertEqual(r["mean_shortfall_MW"], gap)
            self.assertEqual(r["night_backup_MW"], 3000)
            self.assertAlmostEqual(r["share_of_Aug_dependable"], .14664, places=4)

    def test_exposure_and_network_are_independent(self):
        self.assertEqual(power.incidence(.50, 0, 0, 1e6, 100)["bill_delta_PHP_month"], 0)
        self.assertEqual(power.incidence(.50, .5, 250000, 1e6, 100)["bill_delta_PHP_month"], 50)
        self.assertEqual(power.incidence(-.50, .5, 0, 1e6, 100)["bill_delta_PHP_month"], -25)
        with self.assertRaises(ValueError):
            power.incidence(1, 1, 250000, 0, 100)

    def test_dated_fx(self):
        prices = power.tariffs()
        for row, expected in (
            (prices["class_averages"]["2024"]["Meralco"]["residential"], 12.14 / 57.2907),
            (prices["class_averages"]["2025"]["Clark Electric"]["industrial"], 6.48 / 57.5051),
            (prices["WESM_2026_05"], 7.02 / 61.441),
            (prices["Shin_Clark_2026_12_ex_VAT"]["purchased_power_only"], 6.698 / 64.029),
        ):
            self.assertAlmostEqual(row["preliminary_USD_kWh"], expected)

    def test_reference_water_and_pue_invariance(self):
        refs = water.results()["reference_metrics_at_100_IT_MW_full_load"]
        self.assertAlmostEqual(refs["AWS_SG_withdrawal"]["water_MLD"], 3.768)
        self.assertAlmostEqual(refs["MS_APAC_cooling_humidification"]["water_MLD"], .6)
        low = water.cooling(100, .75, 1.25, 1.57, .5)
        high = water.cooling(100, .75, 1.60, 1.57, .5)
        self.assertNotEqual(low["annual_facility_MWh"], high["annual_facility_MWh"])
        self.assertEqual(low["water_MLD"], high["water_MLD"])
        self.assertAlmostEqual(low["remaining_makeup_MLD"] + low["reclaimed_MLD"], 2.826)
        self.assertEqual(water.cooling(100, 1, 1.4, 1.57, 1)["remaining_makeup_MLD"], 0)

    def test_generation_water_is_separate(self):
        coal = water.indirect_generation_water(365000, 2600, 3800)
        self.assertAlmostEqual(coal["consumption_MLD"], 2.6)
        self.assertAlmostEqual(coal["withdrawal_MLD"], 3.8)
        rows = water.results()["off_site_single_fuel_no_line_losses"]
        gas = next(r for r in rows if r["technology"] == "gas_CCGT")
        self.assertAlmostEqual(gas["consumption_L_MWh"], 776.00941572)
        with self.assertRaises(ValueError):
            water.indirect_generation_water(1, 300, 200)

    def test_storage_and_losses(self):
        self.assertEqual(water.storage_m3(65, 90), 5_850_000)
        self.assertEqual(water.storage_m3(130, 120), 15_600_000)
        self.assertEqual(water.storage_m3(90, 120, inflow_mld=20, losses_mld=5), 9_000_000)
        self.assertEqual(water.storage_m3(65, 90, inflow_mld=90), 0)
        self.assertAlmostEqual(
            water.gross_storage_m3(65, 120, losses_mld=10, dead_storage_fraction=0.20),
            11_250_000,
        )
        self.assertAlmostEqual(
            water.gross_storage_m3(90, 120, losses_mld=10, dead_storage_fraction=0.20),
            15_000_000,
        )
        with self.assertRaises(ValueError):
            water.gross_storage_m3(65, 120, dead_storage_fraction=1.0)

    def test_invalid_units(self):
        for args in ((100, 1.01, 1.3, .25), (100, 1, .99, .25), (100, 1, 1, -1),
                     (float("nan"), 1, 1, 1), (True, 1, 1, 1), (100, 1, 1, 1, 1.1)):
            with self.assertRaises(ValueError):
                water.cooling(*args)


class FiscalTests(unittest.TestCase):
    def test_train_kinks_monotonic_and_inverse(self):
        for income, due in ((250000, 0), (400000, 22500), (800000, 102500),
                            (2000000, 402500), (8000000, 2202500)):
            self.assertEqual(fiscal.tax(income), due)
            self.assertLessEqual(fiscal.tax(income - 1), due)
            self.assertGreater(fiscal.tax(income + 1), due)
            for amount in (income - 1, income, income + 1):
                if amount > 250000:
                    self.assertAlmostEqual(12 * fiscal.monthly_equivalent(fiscal.tax(amount), 1), amount)
        with self.assertRaises(ValueError):
            fiscal.monthly_equivalent(0, 1)

    def test_dsp006_horizon(self):
        self.assertAlmostEqual(fiscal.monthly_equivalent(68e9, 190000), 151798.245614, places=5)
        self.assertAlmostEqual(fiscal.monthly_equivalent(75e9, 130000), 215117.521368, places=5)
        self.assertEqual(fiscal.results()["if_65806_monthly_taxable_190k_PHP_year"], 19_082_536_000)
        rows = fiscal.worker_tax()
        for r in rows:
            annual = fiscal.tax(12 * r["monthly_taxable_PHP_worker"])
            self.assertAlmostEqual(annual * r["workers"] * r["years"], r["total_PHP"], delta=.001)
        cumulative = [r["annual_tax_PHP_worker"] for r in rows if r["years"] == 25]
        self.assertAlmostEqual(min(cumulative), 14315.78947368)
        self.assertAlmostEqual(max(cumulative), 23076.92307692)

    def test_dsp005_grace_advance_and_unknowns(self):
        lease = fiscal.lease_benchmark()
        case = lease["IE1_linear_comparator"]
        self.assertAlmostEqual(lease["gross_ha"], 1618.74256896)
        self.assertAlmostEqual(case["advance_PHP_incl_VAT"], 3884982165.504, places=3)
        self.assertAlmostEqual(case["advance_PHP_ex_VAT"], 3468734076.343, places=3)
        self.assertAlmostEqual(case["two_year_face_rent_PHP_incl_VAT"], 2589988110.336, places=3)
        self.assertAlmostEqual(case["scaled_floor_PHP"], 43706049361.92, places=2)
        for field in ("advance_PHP", "year_3_plus_PHP_m2_year", "duration_years", "capex_floor_PHP"):
            self.assertIsNone(lease["DOC_001"][field])

    def test_npv_requires_terms_and_complete_cash_flows(self):
        terms = dict.fromkeys(fiscal.TERMS, 0)
        terms["duration_years"] = 3
        flows = ([-100, 121, 0, 0], [0, 11, 0, 0], .1)
        self.assertAlmostEqual(fiscal.public_npv(terms, *flows)["incremental_npv_PHP"], 0)
        for key in terms:
            missing = fiscal.public_npv({**terms, key: None}, *flows)
            self.assertEqual(missing["status"], "insufficient_data")
            self.assertIsNone(missing["incremental_npv_PHP"])
        self.assertIsNone(fiscal.public_npv(terms, [0, 0, None, 0], *flows[1:])["incremental_npv_PHP"])
        for series in ([1], [1, 2, float("inf"), 4]):
            with self.assertRaises(ValueError):
                fiscal.public_npv(terms, series, *flows[1:])
        with self.assertRaises(ValueError):
            fiscal.public_npv("bad", *flows)
        long_terms = {**terms, "duration_years": 500}
        with self.assertRaises(ValueError):
            fiscal.public_npv(long_terms, [0] * 501, [0] * 501, -0.99)

    def test_proposed_hb11758_split_comparator(self):
        split = fiscal.hb_11758_split(1_000_000)
        self.assertEqual(split["status"], "proposed_bill_not_enacted")
        self.assertEqual(split["national_PHP"], 20_000)
        self.assertEqual(split["province_PHP"], 10_000)
        self.assertEqual(split["host_LGU_PHP"], 10_000)
        self.assertEqual(split["AIDA_PHP"], 10_000)
        self.assertIsNone(split["actual_Capas_PHP"])

    def test_tax_bases_and_no_local_surcharge_on_scit(self):
        r = fiscal.corporate_tax(80, 60, 100, 90, .02, 40, 10)
        self.assertEqual(r["ordinary_CIT_PHP"], 800)
        self.assertEqual(r["ITH_then_EDR_incl_local_PHP"], 432)
        self.assertEqual(r["ITH_then_SCIT_incl_ITH_local_PHP"], 168)
        self.assertEqual(fiscal.corporate_tax(10, 10, 100, 100, 0)["ordinary_CIT_minus_SCIT_path_PHP"], -2.5)
        for years, holiday in ((41, 0), (40, 11), (5, 6)):
            with self.assertRaises(ValueError):
                fiscal.corporate_tax(1, 1, 1, 1, 0, years, holiday)
        self.assertTrue(fiscal.threshold_met(50e9))
        self.assertTrue(fiscal.threshold_met(None, 10000))
        self.assertIsNone(fiscal.threshold_met(49e9))
        self.assertFalse(fiscal.threshold_met(49e9, 9999))

    def test_jobs_and_area(self):
        r = fiscal.employment(3000, 130000, 3000, fiscal.AREA_HA)
        self.assertEqual(r["Irish_proxy_DC_ops_FTE"], 5400)
        self.assertAlmostEqual(r["target_per_gross_ha"], 80.31, places=2)
        self.assertIsNone(r["ATP_or_other_required_FTE_ha"])
        mixed = fiscal.employment(3000, 190000, 1500, fiscal.AREA_HA / 2)
        self.assertEqual(mixed["remaining_FTE_required"], 187300)


class DistributionAndCLITests(unittest.TestCase):
    def test_income_and_transfer_boundaries(self):
        data = homes.results()
        profiles = data["hypothetical_profiles"]
        self.assertEqual(len({p["name"] for p in profiles}), 9)
        for p in profiles:
            scenarios = p["per_100_kWh_and_one_extra_workday"]
            self.assertEqual([s["extra_bill_PHP_month"] for s in scenarios[:3]], [25, 50, 100])
            self.assertIsNone(p["actual_transfer_PHP"])
        split = data["if_Capas_were_eligible_host_per_million_PHP_gross"]
        self.assertEqual(split["host_LGU_PHP"], 20000)
        self.assertIsNone(split["actual_Capas_PHP"])
        hb_split = data["if_proposed_HB_11758_sec28_enacted_per_million_PHP_gross"]
        self.assertEqual(hb_split["host_LGU_PHP"], 10000)
        self.assertIsNone(hb_split["actual_Capas_PHP"])

    def test_wage_step_farm_stock_and_firm_cost(self):
        profiles = homes.results()["hypothetical_profiles"]
        shifts = profiles[0]["per_100_kWh_and_one_extra_workday"]
        self.assertEqual(shifts[0]["partial_monthly_change_PHP"], 575)
        self.assertEqual(shifts[3]["partial_monthly_change_PHP"], 620)
        farm = homes.exposure(100, .50, paid_days=1, daily_pay=570, farm_hectares=2)
        self.assertEqual(farm["one_time_farm_offer_analogue_PHP"], 600000)
        self.assertEqual(farm["partial_monthly_change_PHP"], 520)
        shop = homes.exposure(100, .50, paid_days=1, daily_pay=590, firm=True)
        self.assertEqual(shop["margin_needed_to_cover_bill_and_payroll_PHP"], 640)
        self.assertIsNone(shop["partial_monthly_change_PHP"])

    def test_cli_reproducibility(self):
        for module in (power, water, fiscal, homes):
            with self.subTest(module=module.__name__):
                cmd = [sys.executable, "-B", module.__file__, "--json"]
                first = subprocess.check_output(cmd, cwd=ROOT)
                self.assertEqual(first, subprocess.check_output(cmd, cwd=ROOT))
                self.assertEqual(json.loads(first), json.loads(json.dumps(module.results(), allow_nan=False)))


if __name__ == "__main__":
    unittest.main()
