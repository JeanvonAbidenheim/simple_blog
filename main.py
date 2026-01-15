from blog import Blog

def main():
    blog = Blog()

    while True:
        print("\n=== SIMPLE BLOGGING PLATFORM ===")
        print("1. Lihat semua postingan")
        print("2. Tambah postingan baru")
        print("3. Keluar")

        choice = input("Pilih menu: ")

        if choice == "1":
            posts = blog.get_posts()
            print("\n=== DAFTAR POSTINGAN ===")
            if not posts:
                print("Belum ada postingan.")
            else:
                for p in posts:
                    print(f"\nID: {p['id']}")
                    print(f"Judul: {p['title']}")
                    print(f"Isi: {p['content']}")

        elif choice == "2":
            title = input("Judul: ")
            content = input("Isi: ")
            blog.add_posts(title, content)
            print("Postingan berhasil ditambahkan!")

        elif choice == "3":
            print("Keluar... ")
            break

        else:
            print("Pilihan tidak valid!")

if __name__ == "__main__":
    main()