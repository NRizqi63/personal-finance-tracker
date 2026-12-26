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