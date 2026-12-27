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

    except ValueError:
        print("Input harus sesuai format!")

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
        
def filter_transaction(transaction):

    print("=" * 15, "Filter Transaksi", "=" * 15)
    print("1. Filter Jenis")
    print("2. Filter Kategori")

    choice = input("Pilih Filter: ")

    filtered_transaction = []


    if choice == "1":
        transaction_type = input("Masukkan jenis (income/expense): ").lower().strip()

        if transaction_type not in["income", "expense"]:
            print("Jenis Transaksi tidak valid!")
            return

        for t in transaction:
            if t["type"] == transaction_type:
                filtered_transaction.append(t)


    elif choice == "2":
        category = input("Masukkan kategori: ").strip()

        for t in transaction:
            if t["category"] == category.lower():
                filtered_transaction.append(t)

    else:
        print("Pilihan tidak valid!")
        return

    if not filtered_transaction:
        print("\nTransaksi tidak ditemukan!")
        return

    print("=" * 15, "Hasil Filter", "=" * 15)

    for t in filtered_transaction:
        print(f"\nID          : {t['id']}")
        print(f"Nama        : {t['nama']}")
        print(f"Jenis       : {t['type']}")
        print(f"Kategori    : {t['category']}")
        print(f"Nominal     : Rp{t['amount']:,}")
        print(f"Pembayaran  : {t['payment']}")
        print("-----------------------------")

def set_budget(budgets):
    print("=" * 15, "Atur Budget", "=" * 15)

    category = input("Masukkan kategori budget: ").strip().title()

    if not category:
        print("Kategori tidak boleh kosong!")
        return  

    try:
        amount = int(input("Masukkan batas budget: Rp"))

        if amount <= 0:
            print("Budget harus lebih dari 0!")
            return

        budgets[category] = amount

        print(f"Budget Kategori {category} berhasil disimpan!")
        print(f"Batas budget: Rp{amount:,}")

    except ValueError:
        print("Nominal harus berupa angka!")

def show_budget(budgets, transaction):
    print("=" * 15, "Budget Management", "=" * 15)

    if not budgets:
        print("Belum ada budget yang dibuat!")
        return

    for category, budget in budgets.items():

        spent = sum(
            t["amount"]
            for t in transaction
            if t["type"] == "expense"
            and t["category"].lower() == category.lower()
        )

        remaining = budget - spent

        print(f"\nKategori     : {category}")
        print(f"Batas Budget : Rp{budget:,}")
        print(f"Terpakai     : Rp{spent:,}")
        print(f"Sisa Budget  : Rp{remaining:,}")

        if spent > budget:
            print("Status : Budget terlampaui!")
        elif spent ==  budget:
            print("Status : Budget habis!")
        else:
            print("Status : Budget aman!")
        print("-----------------------------")

while True:
    print("\nPersonal Tracker")
    print("1. Catat Pemasukan")
    print("2. Catat Pengeluaran")
    print("3. Lihat Saldo")
    print("4. Edit transaksi")
    print("5. Hapus transaksi")
    print("6. Riwayat transaksi")
    print("7. Filter Transaksi")
    print("8. Set Budget")
    print("9. Lihat Budget")
    print("10. Keluar")

    choice = int(input("Pilih: "))

    if choice == 1:
        add_income()
    elif choice == 2:
        add_expense()
    elif choice == 3:
        show_balance()
    elif choice == 4:
        edit_transaction(transaction)
    elif choice == 5:
        delete_transaction(transaction)
    elif choice == 6:
        show_transaction(transaction)
    elif choice == 7:
        filter_transaction(transaction)
    elif choice == 8:
        set_budget(budgets)
    elif choice == 9:
        show_budget(budgets, transaction)
    elif choice == 10:
        break
    else:
        print("Pilihan Tidak Ada!")
