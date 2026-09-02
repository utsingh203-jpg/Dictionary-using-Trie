from PIL import Image, ImageDraw, ImageFont


class TrieNode:
    def __init__(self):
        self.children = {}
        self.is_end = False


class Trie:
    def __init__(self):
        self.root = TrieNode()

    def insert(self, word):
        node = self.root
        for ch in word:
            if ch not in node.children:
                node.children[ch] = TrieNode()
            node = node.children[ch]
        node.is_end = True

    def search(self, word):
        node = self.root
        for ch in word:
            if ch not in node.children:
                return False
            node = node.children[ch]

        if node.is_end:
            return True

        return False

    def autocomplete(self, prefix):
        node = self.root

        for ch in prefix:
            if ch not in node.children:
                return []

            node = node.children[ch]

        result = []

        def dfs(cur, path):
            if cur.is_end:
                result.append(prefix + path)

            for c, nxt in cur.children.items():
                dfs(nxt, path + c)

        dfs(node, "")
        return result

    def all_words(self):
        result = []

        def dfs(node, path):
            if node.is_end:
                result.append(path)

            for ch, nxt in node.children.items():
                dfs(nxt, path + ch)

        dfs(self.root, "")
        return result


# ---------------- IMAGE ----------------

def create_word_image(word):
    img = Image.new("RGB", (400, 150), "lightyellow")
    d = ImageDraw.Draw(img)

    d.text((30, 60), word, fill="black", font=ImageFont.load_default())

    filename = f"{word}.png"

    img.save(filename)

    try:
        img.show()
    except:
        pass

    return filename


# ---------------- MAIN ----------------

def main():

    trie = Trie()

    while True:

        print("\n===== SEARCH ENGINE DICTIONARY =====")
        print("1. Insert Word")
        print("2. Search Word")
        print("3. Autocomplete")
        print("4. Generate Image")
        print("5. Show All Words")
        print("6. Exit")
        print("7. Search + Generate Image")

        choice = input("Enter Choice: ").strip()

        if choice == "1":

            trie.insert(input("Enter Word: ").lower())

            print("Word inserted successfully!")

            input("\nPress Enter to continue...")

        elif choice == "2":

            w = input("Enter Word: ").lower()

            print("Found!" if trie.search(w) else "Not Found!")

            input("\nPress Enter to continue...")

        elif choice == "3":

            p = input("Enter Prefix: ").lower()

            ans = trie.autocomplete(p)

            print("Suggestions:", ans if ans else "No suggestions")

            input("\nPress Enter to continue...")

        elif choice == "4":

            w = input("Enter Word: ").lower()

            print("Image saved as", create_word_image(w))

            input("\nPress Enter to continue...")

        elif choice == "5":

            print("\n===== ALL WORDS IN DICTIONARY =====")

            words = trie.all_words()

            if words:
                for word in words:
                    print(word)
            else:
                print("Dictionary is Empty")

            input("\nPress Enter to continue...")

        elif choice == "6":

            print("Thank you!")

            break

        elif choice == "7":

            w = input("Enter Word: ").lower()

            if trie.search(w):

                print("Image saved as", create_word_image(w))

            else:

                print("Word not found.")

                if input("Insert this word? (y/n): ").lower() == "y":

                    trie.insert(w)

                    print("Image saved as", create_word_image(w))

            input("\nPress Enter to continue...")

        else:

            print("Invalid Choice!")

            input("\nPress Enter to continue...")


if __name__ == "__main__":
    main()