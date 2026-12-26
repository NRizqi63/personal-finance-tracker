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
        
def edit_transaction(transaction):
    if not transaction:
        print("Belum ada transaksi.")
        return

    show_transaction()

    try:
        transaction_id = int(input("\nMasukkan ID Transaksi: "))

        selected_transaction = None

        for t in transaction:
            if t["id"] == transaction_id:
                selected_transaction = t
                break

        if selected_transaction is None:
            print("Transaksi tidak ditemukan!")
            return

        print("\nKosongkan input jika tidak ingin mengubah data.")

        new_amount = input(f"Nominal baru [{selected_transaction['amount']}]: ")

        if new_amount:
            amount = int(new_amount)

            if amount <= 0:
                print("Nominal harus lebih dari 0.")
                return

            selected_transaction["amount"] = amount

        new_category = input(f"Kategori Baru [{selected_transaction['category']}]: ")

        if new_category.strip():
            selected_transaction["category"] = new_category.strip()

        new_name = input(f"Nama Transaksi baru [{selected_transaction}]: ")

        if new_name.strip():
            selected_transaction["nama"] = new_name.strip()

        new_payment = input(f"Metode pembayaran baru [{selected_transaction}]: ")

        if new_payment.strip():
            selected_transaction["payment"] = new_payment.strip()

        print("\nTransaksi berhasil diperbarui!")

def delete_transaction(transaction):
    if not transaction:
        print("Belum ada transaksi.")
        return

    print("=" * 15, "Riwayat Transaksi", "=" * 15)

    for t in transaction:
        print(f"ID: {t['id']} | {t['nama']} | Rp{t['amount']}")

    try:
        transaction_id = int(input("Masukkan ID transaksi yang ingin dihapus: "))

        selected_transaction = None

        for t in transaction:
            if t["id"] == transaction_id:
                selected_transaction = t
                break

        if selected_transaction is None:
            print("Transaksi tidak ditemukan!")
            return

        print(f"\nTransaksi: {selected_transaction['nama']}")
        confirmation = input("Yakin ingin menghapus? y/n: ").lower()

        if confirmation == "y":
            transaction.remove(selected_transaction)
            print("Transaksi berhasil dihapus!")

        else:
            print("Penghapusan dibatalkan.")

    except ValueError:
        print("ID harus berupa angka!")

    except ValueError:
        print("Input harus sesuai format!")

def show_transaction(transaction):
    if not transaction:
        print("Belum ada transaksi.")
        return

    print("=" * 15, "Riwayat Transaksi", "=" * 15)

    for t in transaction:
        print(f"\nID: {t['id']}")
        print(f"Nama: {t['nama']}")
        print(f"Jenis: {t['type']}")
        print(f"Kategori: {t['category']}")
        print(f"Nominal: Rp{t['amount']}")
        print(f"Pembayaran: {t['payment']}")

        print("-" * 30)
