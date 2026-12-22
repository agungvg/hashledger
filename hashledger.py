"""HashLedger: hash-chained miner reward proofs for Parano1d."""
import hashlib, json

def entry_hash(prev: str, miner: str, hashrate: float, reward: float, ts: int) -> str:
    body = json.dumps({"prev": prev, "miner": miner, "hashrate": hashrate,
                       "reward": reward, "ts": ts}, sort_keys=True)
    return hashlib.sha256(body.encode()).hexdigest()

class Ledger:
    def __init__(self): self.entries = []
    def add(self, miner: str, hashrate: float, reward: float, ts: int) -> dict:
        prev = self.entries[-1]["hash"] if self.entries else "0" * 64
        e = {"prev": prev, "miner": miner, "hashrate": hashrate,
             "reward": reward, "ts": ts,
             "hash": entry_hash(prev, miner, hashrate, reward, ts)}
        self.entries.append(e); return e
    def verify(self) -> bool:
        prev = "0" * 64
        for e in self.entries:
            if e["prev"] != prev: return False
            if e["hash"] != entry_hash(prev, e["miner"], e["hashrate"], e["reward"], e["ts"]):
                return False
            prev = e["hash"]
        return True
    def totals(self) -> dict:
        t = {}
        for e in self.entries: t[e["miner"]] = t.get(e["miner"], 0) + e["reward"]
        return t

if __name__ == "__main__":
    led = Ledger()
    led.add("miner-a", 120.5, 1.25, 1767225600)
    led.add("miner-b", 98.0, 1.02, 1767229200)
    print(json.dumps({"valid": led.verify(), "totals": led.totals(),
                      "entries": led.entries}, indent=2))
