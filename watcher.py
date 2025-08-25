import time
from typing import Dict, List

from rich.console import Console

from config import CHAINS
from clients import EVMClient
from utils import load_addresses, send_telegram_message
from display import print_table, print_changes

console = Console()


def init_clients(selected: Dict[str, List[str]]):
    clients = {}
    for chain_key, addrs in selected.items():
        if not addrs:
            continue
        cfg = CHAINS.get(chain_key)
        if not cfg:
            console.print(f"[yellow]Unknown chain {chain_key}[/]")
            continue
        try:
            if cfg.kind == "evm":
                clients[chain_key] = EVMClient(chain_key, cfg)
        except Exception as e:
            console.print(f"[red]Error connecting to {cfg.name}: {e}[/]")
    return clients


def poll(interval: int = 30):
    addresses = load_addresses()
    clients = init_clients(addresses)
    if not clients:
        console.print("[red]No active clients. Check RPC URLs and addresses.[/]")
        return

    last = {}
    console.rule("[bold]Start Monitoring[/bold]")
    while True:
        snapshot = {}
        high_balance_addresses = []
        for chain_key, addrs in addresses.items():
            if not addrs or chain_key not in clients:
                continue
            c = clients[chain_key]
            for a in addrs:
                try:
                    bal = c.balance_of(a)
                    snapshot[(chain_key, a)] = bal
                    if bal > 100:  # Assuming the balance is in USD
                        high_balance_addresses.append(f"{chain_key}:{a} - ${bal:.2f}")
                except Exception as e:
                    console.print(f"[red]{chain_key}:{a} -> Error: {e}[/]")

        console.clear()
        print_table(snapshot)

        diffs = []
        for k, v in snapshot.items():
            pv = last.get(k)
            if pv is not None and abs(v - pv) > 0:
                diffs.append((k[0], k[1], pv, v, v - pv))

        if diffs:
            print_changes(diffs)

        if high_balance_addresses:
            message = "Addresses with balance over $100:\n" + "\n".join(high_balance_addresses)
            send_telegram_message(message)

        last = snapshot
        time.sleep(interval)
