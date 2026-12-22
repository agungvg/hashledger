from hashledger import Ledger
def test_chain_and_totals():
    led = Ledger(); led.add("a", 100, 1.0, 1); led.add("a", 110, 1.1, 2); led.add("b", 90, 0.9, 3)
    assert led.verify() and abs(led.totals()["a"] - 2.1) < 1e-9
def test_tamper_detected():
    led = Ledger(); led.add("a", 100, 1.0, 1); led.entries[0]["reward"] = 999
    assert not led.verify()
