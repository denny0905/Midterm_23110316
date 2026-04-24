import random
import time
import string


def display_text(text_words, secret_word, guessed_letters):
    result = []

    for word in text_words:
        if word == secret_word:
            temp = ""
            for letter in word:
                if letter in guessed_letters:
                    temp += letter
                else:
                    temp += "_"
            result.append(temp)
        else:
            result.append(word)

    return " ".join(result)


# ===== MAIN =====
text = input("Nhập một đoạn văn: ").lower()

# bỏ dấu câu
for p in string.punctuation:
    text = text.replace(p, "")

text_words = text.split()

if len(text_words) == 0:
    print("Đoạn văn không hợp lệ.")
    exit()

secret_word = random.choice(text_words)

guessed_letters = []
wrong_count = 0
max_wrong = 5

print("=== GAME ĐIỀN TỪ ===")
print("Câu sau khi đã ẩn từ:")
print(display_text(text_words, secret_word, guessed_letters))

start_time = time.time()

while wrong_count < max_wrong:
    guess = input("Nhập 1 chữ cái hoặc nhập nguyên từ: ").lower().strip()

    if guess == "":
        print("Không được để trống.")
        continue

    if guess == secret_word:
        print("Đúng! Bạn đã đoán được nguyên từ.")

        for letter in secret_word:
            if letter not in guessed_letters:
                guessed_letters.append(letter)

        print(display_text(text_words, secret_word, guessed_letters))
        break

    elif len(guess) == 1:
        if guess in guessed_letters:
            print("Đã nhập chữ này rồi.")
            continue

        guessed_letters.append(guess)

        if guess in secret_word:
            print("Đúng")
        else:
            wrong_count += 1
            print("Sai - còn", max_wrong - wrong_count, "lượt")

    else:
        wrong_count += 1
        print("Sai từ - còn", max_wrong - wrong_count, "lượt")

    current_display = display_text(text_words, secret_word, guessed_letters)
    print(current_display)

    if "_" not in current_display:
        print("Bạn thắng! Từ là:", secret_word)
        break

end_time = time.time()
total_time = round(end_time - start_time, 2)

if wrong_count == max_wrong:
    print("Bạn thua!")
    print("Từ đúng:", secret_word)

print("Thời gian:", total_time, "giây")
print("Lượt sai còn:", max_wrong - wrong_count)


# ===== GHI FILE =====
with open("bai4.txt", "w", encoding="utf-8") as file:
    file.write("=== KẾT QUẢ GAME ===\n")
    file.write(f"Đoạn văn: {text}\n")
    file.write(f"Từ bí mật: {secret_word}\n")
    file.write(f"Chữ đã đoán: {guessed_letters}\n")
    file.write(f"Sai: {wrong_count}\n")
    file.write(f"Còn lượt: {max_wrong - wrong_count}\n")
    file.write(f"Thời gian: {total_time} giây\n")

print("Đã lưu file bai4.txt")