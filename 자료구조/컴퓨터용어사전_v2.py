import tkinter as tk
from tkinter import messagebox, scrolledtext


class ComputerDictionaryApp:
    def __init__(self, root):
        self.root = root
        self.root.title("컴퓨터 용어 사전")
        self.root.geometry("700x700")

        self.dic = {
            "변수": "데이터를 저장하는 이름이 있는 메모리 공간",
            "CPU": "컴퓨터의 중앙처리장치",
            "함수": "특정 작업을 수행하는 코드의 집합",
            "RAM": "컴퓨터의 주기억장치",
        }

        title_label = tk.Label(
            root,
            text="*** 컴퓨터 용어 사전 ***",
            font=("Arial", 16, "bold"),
            fg="darkblue",
        )
        title_label.pack(pady=10)

        search_frame = tk.Frame(root)
        search_frame.pack(pady=10, padx=20, fill=tk.X)

        search_label = tk.Label(
            search_frame, text="검색할 단어:", font=("Arial", 11, "bold")
        )
        search_label.pack(side=tk.LEFT, padx=(0, 10))

        self.search_entry = tk.Entry(search_frame, font=("Arial", 11), width=30)
        self.search_entry.pack(side=tk.LEFT, padx=(0, 10), fill=tk.X, expand=True)
        self.search_entry.bind("<Return>", lambda event: self.search_word())

        btn_search = tk.Button(
            search_frame,
            text="검색",
            command=self.search_word,
            font=("Arial", 10, "bold"),
            bg="lightblue",
            width=10,
        )
        btn_search.pack(side=tk.LEFT, padx=5)

        registration_frame = tk.LabelFrame(
            root, text="새 단어 등록", font=("Arial", 11, "bold")
        )
        registration_frame.pack(pady=10, padx=20, fill=tk.X)

        tk.Label(registration_frame, text="단어:").grid(
            row=0, column=0, padx=(10, 5), pady=8
        )
        self.word_entry = tk.Entry(registration_frame, font=("Arial", 11), width=20)
        self.word_entry.grid(row=0, column=1, padx=5, pady=8)

        tk.Label(registration_frame, text="뜻:").grid(
            row=0, column=2, padx=(10, 5), pady=8
        )
        self.meaning_entry = tk.Entry(registration_frame, font=("Arial", 11))
        self.meaning_entry.grid(row=0, column=3, padx=5, pady=8, sticky="ew")
        self.meaning_entry.bind("<Return>", lambda event: self.add_word())

        btn_add = tk.Button(
            registration_frame,
            text="등록",
            command=self.add_word,
            font=("Arial", 10, "bold"),
            bg="lightgreen",
            width=8,
        )
        btn_add.grid(row=0, column=4, padx=10, pady=8)
        registration_frame.columnconfigure(3, weight=1)

        list_frame = tk.LabelFrame(
            root, text="등록된 단어 목록", font=("Arial", 11, "bold")
        )
        list_frame.pack(pady=10, padx=20, fill=tk.X)

        self.button_frame = tk.Frame(list_frame)
        self.button_frame.pack(pady=10, padx=10, fill=tk.X)
        self.refresh_word_buttons()

        result_frame = tk.LabelFrame(
            root, text="검색 결과", font=("Arial", 11, "bold")
        )
        result_frame.pack(pady=10, padx=20, fill=tk.BOTH, expand=True)

        self.result_text = scrolledtext.ScrolledText(
            result_frame, height=12, width=80, font=("Courier", 10), wrap=tk.WORD
        )
        self.result_text.pack(padx=10, pady=10, fill=tk.BOTH, expand=True)

        button_bottom_frame = tk.Frame(root)
        button_bottom_frame.pack(pady=10)

        btn_clear = tk.Button(
            button_bottom_frame,
            text="초기화",
            command=self.clear_result,
            font=("Arial", 10),
            bg="lightcoral",
            width=15,
        )
        btn_clear.pack(side=tk.LEFT, padx=5)

        btn_all = tk.Button(
            button_bottom_frame,
            text="전체 보기",
            command=self.show_all,
            font=("Arial", 10),
            bg="lightgreen",
            width=15,
        )
        btn_all.pack(side=tk.LEFT, padx=5)

    def refresh_word_buttons(self):
        """등록된 단어 버튼 목록을 갱신합니다."""
        for button in self.button_frame.winfo_children():
            button.destroy()

        for word in self.dic:
            btn = tk.Button(
                self.button_frame,
                text=word,
                command=lambda selected_word=word: self.select_word(selected_word),
                font=("Arial", 10),
                bg="lightyellow",
                relief=tk.RAISED,
                padx=10,
            )
            btn.pack(side=tk.LEFT, padx=5)

    def add_word(self):
        """새 단어와 뜻을 사전에 등록합니다."""
        word = self.word_entry.get().strip()
        meaning = self.meaning_entry.get().strip()

        if not word or not meaning:
            messagebox.showwarning("경고", "단어와 뜻을 모두 입력하세요!")
            return

        key = word.upper()
        if key in self.dic:
            messagebox.showwarning("경고", "이미 등록된 단어입니다!")
            return

        self.dic[key] = meaning
        self.refresh_word_buttons()
        self.word_entry.delete(0, tk.END)
        self.meaning_entry.delete(0, tk.END)
        self.clear_result()
        self.result_text.insert(tk.END, f"【 {key} 】\n\n단어가 등록되었습니다.\n")
        messagebox.showinfo("등록 완료", f"'{key}' 단어를 등록했습니다.")

    def search_word(self):
        """단어 검색"""
        word = self.search_entry.get().strip()

        if not word:
            messagebox.showwarning("경고", "검색할 단어를 입력하세요!")
            return

        self.select_word(word)

    def select_word(self, word):
        """단어 선택 시 처리"""
        self.clear_result()
        key = word.upper()

        if key in self.dic:
            result = f"【 {key} 】\n\n정의: {self.dic[key]}\n"
        else:
            result = f"검색 단어: '{word}'\n\n사전에 없는 단어입니다.\n"

        self.result_text.insert(tk.END, result)
        self.search_entry.delete(0, tk.END)

    def show_all(self):
        """전체 단어 목록 표시"""
        self.clear_result()
        result = "=== 전체 단어 목록 ===\n\n"

        for word, meaning in self.dic.items():
            result += f"【 {word} 】\n"
            result += f"정의: {meaning}\n\n"

        self.result_text.insert(tk.END, result)

    def clear_result(self):
        """결과 영역 초기화"""
        self.result_text.delete(1.0, tk.END)


if __name__ == "__main__":
    root = tk.Tk()
    app = ComputerDictionaryApp(root)
    root.mainloop()
