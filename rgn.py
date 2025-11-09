import random
import string

class rgn:
    def __init__(self):
        pass

    def randoms(self, l1 , l2 , l3):
        sum1 = ""
        sum1 += str(random.randint(0, l1))
        sum1 += ''.join(random.choices(string.ascii_letters, k=l2))
        sum1 += ''.join(random.choices(string.punctuation, k=l3))
        chars = list(sum1)
        random.shuffle(chars)
        return ''.join(chars)

    def random_simp(self, num, l1, l2, l3):
        chars = ""
        if l1:
            chars += string.digits
        if l2:
            chars += string.ascii_letters
        if l3:
            chars += string.punctuation

        if not chars:
            return ""  # אם לא נבחר שום סוג תווים

        # יוצרים רשימה רנדומלית באורך המבוקש
        password = ''.join(random.choice(chars) for _ in range(num))
        return password

    def random_num(seld ,langs):
        return random.randint(0, langs)

    def random_string(self,length):
        return ''.join(random.choices(string.ascii_letters, k=length))
    def spacial_char(length):
        return ''.join(random.choices(string.punctuation, k=length))
