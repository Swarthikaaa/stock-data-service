from storage.repository import save, get_last

def test_save_and_last():
    sample = {
        "ticker": "TEST",
        "open": 10,
        "high": 20,
        "low": 5,
        "close": 15,
        "volume": 100,
        "date": "2025-01-01"
    }
    save(sample)
    last = get_last()
    assert last[0] == "TEST"
