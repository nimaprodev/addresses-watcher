import os
from web3 import Web3
from web3.middleware import geth_poa_middleware

from config import ChainConfig, USDT_CONTRACTS, ERC20_ABI


class EVMClient:
    def __init__(self, chain_key: str, cfg: ChainConfig):
        rpc_url = os.getenv(cfg.rpc_url_env)
        if not rpc_url:
            raise RuntimeError(f"ENV {cfg.rpc_url_env} not set")
        self.web3 = Web3(Web3.HTTPProvider(rpc_url, request_kwargs={"timeout": 20}))
        if cfg.poa:
            self.web3.middleware_onion.inject(geth_poa_middleware, layer=0)
        self.contract = self.web3.eth.contract(
            address=Web3.to_checksum_address(USDT_CONTRACTS[chain_key]), abi=ERC20_ABI
        )
        self.decimals = self.contract.functions.decimals().call()
        self.symbol = self.contract.functions.symbol().call()

    def balance_of(self, address: str) -> float:
        checksum = Web3.to_checksum_address(address)
        raw = self.contract.functions.balanceOf(checksum).call()
        return raw / (10**self.decimals)
