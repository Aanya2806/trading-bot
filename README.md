# Trading Bot

## Features

- MARKET orders
- LIMIT orders
- Validation
- Logging

## Installation

Create virtual environment:

```bash
python -m venv venv
```

Activate environment:

```bash
.\venv\Scripts\activate
```

Install dependencies:

```bash
pip install -r requirements.txt
```

## Run MARKET Order

```bash
python -m bot.cli --symbol BTCUSDT --side BUY --type MARKET --quantity 0.001
```

## Run LIMIT Order

```bash
python -m bot.cli --symbol BTCUSDT --side SELL --type LIMIT --quantity 0.001 --price 95000
```