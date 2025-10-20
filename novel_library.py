# =======================================================
# 🌸 URDU NOVEL MANAGEMENT SYSTEM by Nazia 📚
# =======================================================
# Made with 💖 for every Novel Lover who believes
# stories can heal, inspire, and live forever ✨

novels = {}
members = {}

# -------------------------------------------------------
# 1️⃣ Display All Novels
# -------------------------------------------------------
def display_all_novels():
    if not novels:
        print("⚠ No novels in the library yet, Nazia!")
        return
    print("\n📚 All Urdu Novels")
    print("--------------------------------------------------")
    for novel in novels.values():
        print(f"📘 Title : {novel['Title']}")
        print(f"✍ Author: {novel['Author']}")
        print(f"⭐ Rating: {novel['Rating']}/5")
        print(f"📦 Status: {'Available' if novel['Available'] else 'Borrowed'}")
        print("--------------------------------------------------")

# -------------------------------------------------------
# 2️⃣ Display Available Novels
# -------------------------------------------------------
def display_available_novels():
    available = [n for n in novels.values() if n["Available"]]
    if not available:
        print("😢 No novels currently available, Nazia.")
        return
    print("\n📖 Available Novels")
    print("--------------------------------------------------")
    for novel in available:
        print(f"📘 {novel['Title']} by {novel['Author']} (⭐ {novel['Rating']}/5)")
    print("--------------------------------------------------")

# -------------------------------------------------------
# 3️⃣ Display All Members
# -------------------------------------------------------
def display_all_members():
    if not members:
        print("👤 No members registered yet, Nazia!")
        return
    print("\n💫 Registered Members")
    print("--------------------------------------------------")
    for name, borrowed in members.items():
        print(f"👤 Member: {name}")
        print(f"📖 Borrowed Novels: {', '.join(borrowed) if borrowed else 'None'}")
        print("--------------------------------------------------")

# -------------------------------------------------------
# 4️⃣ Search Novels
# -------------------------------------------------------
def search_novel():
    query = input("🔍 Enter title or author to search: ").strip().lower()
    results = [n for n in novels.values() if query in n["Title"].lower() or query in n["Author"].lower()]
    if not results:
        print("😔 No matches found, Nazia!")
        return
    print("\n🔎 Search Results:")
    print("--------------------------------------------------")
    for novel in results:
        print(f"📘 {novel['Title']} by {novel['Author']} (⭐ {novel['Rating']}/5)")
    print("--------------------------------------------------")

# -------------------------------------------------------
# 5️⃣ Borrow a Novel
# -------------------------------------------------------
def borrow_novel():
    name = input("👤 Enter your name: ").strip().title()
    title = input("📘 Enter novel title: ").strip().title()
    key = title.lower()
    if key not in novels:
        print("⚠ Novel not found!")
        return
    if not novels[key]["Available"]:
        print("❌ This novel is already borrowed.")
        return
    novels[key]["Available"] = False
    members.setdefault(name, []).append(title)
    print(f"✅ {name} borrowed '{title}' successfully! 🌸")

# -------------------------------------------------------
# 6️⃣ Return a Novel
# -------------------------------------------------------
def return_novel():
    name = input("👤 Enter your name: ").strip().title()
    title = input("📘 Enter novel title: ").strip().title()
    key = title.lower()
    if key not in novels or title not in members.get(name, []):
        print("⚠ No record found for this borrowing!")
        return
    novels[key]["Available"] = True
    members[name].remove(title)
    print(f"📖 '{title}' returned successfully! 💕")

# -------------------------------------------------------
# 7️⃣ View Member’s Borrowed Novels
# -------------------------------------------------------
def view_member_borrowed():
    name = input("👤 Enter member name: ").strip().title()
    borrowed = members.get(name)
    if not borrowed:
        print(f"😅 {name} has not borrowed any novels yet.")
        return
    print(f"\n📚 {name}'s Borrowed Novels:")
    print("--------------------------------------------------")
    for b in borrowed:
        print(f"📘 {b}")
    print("--------------------------------------------------")

# -------------------------------------------------------
# 8️⃣ View Overdue Novels (Demo)
# -------------------------------------------------------
def view_overdue_novels():
    print("📅 Overdue Novels Feature Coming Soon, Nazia! 🕒")

# -------------------------------------------------------
# 9️⃣ Library Report
# -------------------------------------------------------
def library_report():
    print("\n📊 Library Report Summary")
    print("--------------------------------------------------")
    total = len(novels)
    borrowed = len([n for n in novels.values() if not n["Available"]])
    available = total - borrowed
    print(f"📚 Total Novels  : {total}")
    print(f"📖 Available     : {available}")
    print(f"📕 Borrowed      : {borrowed}")
    print(f"👤 Total Members : {len(members)}")
    print("--------------------------------------------------")

# -------------------------------------------------------
# 🔟 Add New Novel
# -------------------------------------------------------
def add_novel():
    title = input("📘 Enter novel title: ").strip().title()
    author = input("✍ Enter author name: ").strip().title()
    try:
        rating = float(input("⭐ Enter rating (0–5): "))
        if rating < 0 or rating > 5:
            print("⚠ Rating must be between 0 and 5!")
            return
    except ValueError:
        print("⚠ Invalid number for rating!")
        return
    key = title.lower()
    if key in novels:
        print("⚠ Novel already exists!")
        return
    novels[key] = {"Title": title, "Author": author, "Rating": rating, "Available": True}
    print(f"✅ Novel '{title}' added successfully! 🌸")

# -------------------------------------------------------
# 11️⃣ Register New Member
# -------------------------------------------------------
def register_member():
    name = input("👤 Enter new member name: ").strip().title()
    if name in members:
        print("⚠ Member already registered!")
        return
    members[name] = []
    print(f"🎉 Welcome {name}! You’re now part of Nazia’s Novel Library 💕")

# -------------------------------------------------------
# 0️⃣ Exit
# -------------------------------------------------------
def exit_program():
    print("\n👋 Goodbye, Nazia 🌸")
    print("📚 Keep reading. Keep dreaming. Keep glowing 💖✨")
    exit()

# -------------------------------------------------------
# 🌟 MAIN MENU 🌟
# -------------------------------------------------------
def main():
    while True:
        print("\n" + "="*58)
        print("              📖 URDU NOVEL MANAGEMENT SYSTEM 📖")
        print("="*58)
        print("1.  Display All Novels")
        print("2.  Display Available Novels")
        print("3.  Display All Members")
        print("4.  Search Novels")
        print("5.  Borrow a Novel")
        print("6.  Return a Novel")
        print("7.  View Member's Borrowed Novels")
        print("8.  View Overdue Novels")
        print("9.  Library Report")
        print("10. Add New Novel")
        print("11. Register New Member")
        print("0.  Exit")
        print("="*58)
        choice = input("Enter your choice (0–11): ").strip()

        if choice == "1":
            display_all_novels()
        elif choice == "2":
            display_available_novels()
        elif choice == "3":
            display_all_members()
        elif choice == "4":
            search_novel()
        elif choice == "5":
            borrow_novel()
        elif choice == "6":
            return_novel()
        elif choice == "7":
            view_member_borrowed()
        elif choice == "8":
            view_overdue_novels()
        elif choice == "9":
            library_report()
        elif choice == "10":
            add_novel()
        elif choice == "11":
            register_member()
        elif choice == "0":
            exit_program()
        else:
            print("⚠ Invalid choice! Please try again, Nazia 💫")

if  __name__ == "__main__":
       main()