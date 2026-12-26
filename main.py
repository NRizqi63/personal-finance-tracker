transaction = []
budgets = {}

def add_income():
    name_transaction = input("Nama Transaksi : ")
    category = input("Kategori : ")
    amount = int(input("Nominal : "))
    payment = input("Metode Pembayaran : ")

    transaction.append({

        "id": len(transaction) + 1,
        "nama": name_transaction,
        "type": "income",
        "category": category,
        "amount": amount,
        "payment": payment,
    })

    print("Pemasukan Berhasil Dicatat!")

def add_expense():
    name_transaction = input("Nama Transaksi : ")
    category = input("Kategori : ")
    amount = int(input("Nominal : "))
    payment = input("Metode Pembayaran : ")

    transaction.append({

        "id": len(transaction) + 1,
        "nama": name_transaction,
        "type": "expense",
        "category": category,
        "amount": amount,
        "payment": payment
    })

    print("Pengeluaran Berhasil Dicatat!")

def show_balance():

    income = sum(
        t["amount"] for t in transaction
        if t["type"] == "income"
    )

    expense = sum(
        t["amount"] for t in transaction
        if t["type"] == "expense"
    )

    print(f"Total Pemasukan: Rp{income:,}")
    print(f"Total Pengeluaran: Rp{expense:,}")
    print(f"Saldo: {income - expense}")

def show_transaction():

    if not transaction:
        print("Belum ada transaksi.")
        return

    print("=" * 15, "Riwayat Transaksi", "=" * 15)

    for t in transaction:
        print(f"\nID: {t['id']}")
        print(f"Nama: {t['nama']}")
        print(f"Jenis: {t['type']}")
        print(f"Kategori: {t['category']}")
        print(f"Nominal: Rp{t['amount']:,}")
        print(f"Pembayaran: {t['payment']}")