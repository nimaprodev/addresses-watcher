from typing import Dict, Tuple
from rich.console import Console
from rich.table import Table
from rich import box

console = Console()


def print_table(snapshot: Dict[Tuple[str, str], float]):
    table = Table(title="USDT Balances", box=box.SIMPLE_HEAVY)
    table.add_column("Chain")
    table.add_column("Address", overflow="fold")
    table.add_column("USDT")
    for (chain, addr), bal in sorted(snapshot.items()):
        table.add_row(chain, addr, f"{bal:,.6f}")
    console.print(table)


def print_changes(diffs):
    console.rule("Changes")
    ch_table = Table(box=box.MINIMAL_DOUBLE_HEAD)
    ch_table.add_column("Chain")
    ch_table.add_column("Address", overflow="fold")
    ch_table.add_column("Prev")
    ch_table.add_column("Now")
    ch_table.add_column("Δ")
    for chain, addr, prev, now, delta in diffs:
        ch_table.add_row(chain, addr, f"{prev:,.6f}", f"{now:,.6f}", f"{delta:,.6f}")
    console.print(ch_table)
