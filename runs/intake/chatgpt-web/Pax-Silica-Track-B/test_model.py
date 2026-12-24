import json
import unittest
from pathlib import Path
from model import results, tax, monthly_equivalent, compare, number, cooling, DATA, BASE

class Checks(unittest.TestCase):
    def test_integrity(self):
        rows=json.loads((BASE/'sources.json').read_text(encoding='utf-8'))
        ids={x['id'] for x in rows}
        self.assertEqual(len(ids),len(rows))
        for r in rows:
            self.assertTrue(all(r.values()))
            self.assertTrue(r['url'].startswith(('https://','http://')))
            self.assertLessEqual(len(r['quote'].split()),25)
        for r in DATA:
            self.assertIn(r['source'],ids)
            self.assertTrue(r['value'] is None or type(r['value']) in (float,int))
            self.assertEqual(r['value'] is None,r['status']=='NOT FOUND')
    def test_area(self):
        v=results()
        self.assertAlmostEqual(v['area_ha'],1618.74256896)
        self.assertAlmostEqual(v['metro_sale_nominal_pct'],100)
        self.assertAlmostEqual(v['gross_grace_comparator_php']/4,results(takeup=.25)['gross_grace_comparator_php'])
    def test_brackets(self):
        for y,t in [(250000,0),(400000,22500),(800000,102500),(2000000,402500),(8000000,2202500)]:
            self.assertEqual(tax(y),t)
        for y in (250001,550000,1000000,2200000,9000000):
            self.assertAlmostEqual(monthly_equivalent(tax(y),1)*12,y)
        self.assertAlmostEqual(monthly_equivalent(75e9,190000),164078.94736842,places=5)
    def test_cooling(self):
        self.assertAlmostEqual(results()['cooling_singapore_withdrawal']['water_MLD'],3.768)
        self.assertEqual(cooling(100,.5,1.2,1)['water_MLD'],cooling(100,.5,1.7,1)['water_MLD'])
        with self.assertRaises(ValueError):cooling(100,1.1,1.2,1)
    def test_electricity(self):
        v=results()
        self.assertEqual(v['hub_full_draw_TWh_year'],26.28)
        for y in ['2024','2025']:
            self.assertAlmostEqual(sum(v['fuel_share_pct'][y].values()),100,places=3)
            self.assertGreater(v['class_usd_per_kwh'][y]['meralco_residential'],0.2)
    def test_missing(self):
        self.assertIsNone(results()['incremental_npv_php'])
        with self.assertRaises(ValueError):number('year_three_rent')
        with self.assertRaises(ValueError):number('bsp_php_per_usd')
        with self.assertRaises(ValueError):compare({'discount_rate':0,'proposal_net_php':[1,None],'alternative_net_php':[0,0]})
        self.assertAlmostEqual(compare({'discount_rate':.1,'proposal_net_php':[-100,121],'alternative_net_php':[0,11]}),0)

if __name__=='__main__':unittest.main()
