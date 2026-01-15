from dataclasses import dataclass

@dataclass
class Stock:
    ticker: str
    open: float
    high: float
    low: float
    close: float
    volume: int
    date: str
