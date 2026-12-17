import unittest
import pandas as pd
import planning_engine as pe

class PlanningEngineTests(unittest.TestCase):
    def setUp(self):
        self.tasks, self.links = pe.sample_project()

    def test_sample_cpm_has_critical_path(self):
        result = pe.cpm(self.tasks, self.links)
        self.assertEqual(len(result), len(self.tasks))
        self.assertGreater(result["EF"].max(), 0)
        self.assertGreater(result["critical"].sum(), 0)

    def test_evm_metrics(self):
        r = pe.evm(4350, 1500, 1400, 1450)
        self.assertAlmostEqual(r["SPI"], 1400/1500, places=6)
        self.assertAlmostEqual(r["CPI"], 1400/1450, places=6)

    def test_boq_reconciliation(self):
        mapped, summary = pe.map_boq_to_wbs(pe.SAMPLE_BOQ, amount_col="harga")
        self.assertEqual(len(mapped), len(pe.SAMPLE_BOQ))
        self.assertAlmostEqual(mapped["harga"].sum(), pe.SAMPLE_BOQ["harga"].sum())

    def test_xer_round_trip_activity_count(self):
        xer = pe.make_xer(self.tasks, self.links)
        tables = pe.parse_xer(xer)
        tasks2, links2 = pe.xer_to_schedule(tables)
        self.assertEqual(len(tasks2), len(self.tasks))
        self.assertEqual(len(links2), len(self.links))

    def test_contract_rag_returns_grounded_chunk(self):
        idx = pe.ContractIndex(pe.SAMPLE_CONTRACT)
        hits = idx.search("denda keterlambatan", k=2)
        self.assertTrue(hits)
        self.assertIn("Pasal", hits[0]["ref"])

    def test_cycle_is_rejected(self):
        tasks = pd.DataFrame([("A","A",1),("B","B",1)], columns=["id","name","duration"])
        links = pd.DataFrame([("A","B","FS",0),("B","A","FS",0)], columns=["pred","succ","type","lag"])
        with self.assertRaises(ValueError):
            pe.cpm(tasks, links)

if __name__ == "__main__":
    unittest.main()
