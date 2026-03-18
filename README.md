# 📈 Binance Futures CLI Trading Bot

A command-line trading bot built in Python that allows users to place **BUY/SELL orders** on **Binance Futures Testnet**.

---

## 🚀 Features

* Place **MARKET** and **LIMIT** orders
* Command-line interface using `Typer`
* Input validation for safe trading
* Order execution summary
* Logging of trades and errors
* Works with Binance Futures **Testnet API**

---

## 🛠️ Tech Stack

* Python 3.10+
* Typer (CLI framework)
* python-binance (API client)
* Logging module

---

## 📁 Project Structure

```
trading-bot/
│
├── bot/
│   ├── client.py          # Binance API integration
│   ├── orders.py          # Order summary formatting
│   ├── validators.py      # Input validation
│   └── logging_config.py  # Logging setup
│
├── cli.py                 # CLI entry point
├── requirements.txt       # Dependencies
├── README.md              # Documentation
└── .env                   # API keys (not committed)
```

---

## ⚙️ Setup Instructions

### 1️⃣ Clone the repository

```bash
git clone < https://github.com/MohdZack3/Trading-Bot >
cd trading-bot
```

---

### 2️⃣ Create virtual environment

```bash
python -m venv venv
venv\Scripts\activate   # Windows
```

---

### 3️⃣ Install dependencies

```bash
pip install -r requirements.txt
```

---

### 4️⃣ Set environment variables

#### Windows (PowerShell):

```powershell
setx BINANCE_API_KEY "your_api_key"
setx BINANCE_API_SECRET "your_api_secret"
```

Restart terminal after this.

---

## 🔑 Binance Testnet Setup

1. Go to: https://testnet.binancefuture.com
2. Login and create API keys
3. Add test USDT balance
4. Use those keys in your environment variables

---

## ▶️ Usage

### 🔹 MARKET Order

```bash
python cli.py BTCUSDT BUY MARKET 0.002
```

---

### 🔹 LIMIT Order

```bash
python cli.py BTCUSDT BUY LIMIT 0.002 --price 60000
```

---

## 📊 Example Output

```
Order Summary: {
  'orderId': 12860829029,
  'status': 'FILLED',
  'executedQty': '0.002',
  'avgPrice': '72937.00000'
}
```

---

## ⚠️ Important Notes

* Minimum order value must be **≥ 100 USDT**
* Works only with **Binance Futures Testnet**
* Do NOT expose API keys publicly

---

## 🧪 Error Handling

The bot handles:

* Invalid inputs
* API errors
* Missing parameters
* Incorrect order configurations

---

## 📌 Future Improvements

* Stop-loss & take-profit orders
* Position tracking
* PnL calculation
* Web dashboard

---

## 👨‍💻 Author

Mohd Zaid

---

## 📄 License

This project is for educational and internship assignment purposes.
