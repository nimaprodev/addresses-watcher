from dataclasses import dataclass
from typing import Dict, Optional

from dotenv import load_dotenv

load_dotenv()


@dataclass
class ChainConfig:
    name: str
    kind: str  # "evm" | "tron"
    rpc_url_env: Optional[str] = None
    poa: bool = False


CHAINS: Dict[str, ChainConfig] = {
    "ethereum": ChainConfig(name="Ethereum", kind="evm", rpc_url_env="ETH_RPC_URL"),
    "bsc": ChainConfig(name="BSC", kind="evm", rpc_url_env="BSC_RPC_URL", poa=True),
    "polygon": ChainConfig(
        name="Polygon", kind="evm", rpc_url_env="POLYGON_RPC_URL", poa=True
    ),
    "tron": ChainConfig(name="TRON", kind="tron", rpc_url_env="TRON_FULLNODE_URL"),
}

USDT_CONTRACTS = {
    "bsc": "0x55d398326f99059fF775485246999027B3197955",
}

ERC20_ABI = [
    {
        "constant": True,
        "inputs": [],
        "name": "decimals",
        "outputs": [{"name": "", "type": "uint8"}],
        "type": "function",
    },
    {
        "constant": True,
        "inputs": [{"name": "account", "type": "address"}],
        "name": "balanceOf",
        "outputs": [{"name": "", "type": "uint256"}],
        "type": "function",
    },
    {
        "constant": True,
        "inputs": [],
        "name": "symbol",
        "outputs": [{"name": "", "type": "string"}],
        "type": "function",
    },
    {
        "constant": True,
        "inputs": [],
        "name": "name",
        "outputs": [{"name": "", "type": "string"}],
        "type": "function",
    },
]
