# Fruit Store Console Application

A menu driven Python program for a fruit market with two roles.

- **Manager:** add, view and update fruit stock.
- **Customer:** view fruits and buy them.

## Run

```
python main.py
```

## Test

```
python -m unittest -v
```

## Files

| File | Work |
|---|---|
| `main.py` | Main menu |
| `controller/fruit_manager.py` | Manager operations |
| `controller/customer.py` | Customer operations |
| `controller/stock.py` | Stock table |
| `controller/validation.py` | Input checking |
| `controller/storage.py` | Saving and loading data (JSON) |
| `controller/transactions.py` | Transaction dictionary and log |

`store_data.json` and `fruit_store.log` are created when the program runs.

## Limitations

- No password for the manager.
- Only one person can use the program at a time.
