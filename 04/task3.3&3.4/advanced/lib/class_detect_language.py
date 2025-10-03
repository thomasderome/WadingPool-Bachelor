import json

class Language_detector:
    def __init__(self):
        self.all_letters = self.get_all_letters()
        self.all_accu_country = self.get_lett_accu_country()

    def get_all_letters(self) -> str:
        with open('data/all_letters.json') as f:
            all_letters = json.load(f)
            f.close()
        
        return all_letters
    
    def get_lett_accu_country(self) -> dict:
        with open('data/letter_frequency_traite.json', 'r') as f:
            data = json.load(f)
            f.close()

        return data
    
    def counter_letter_in_text(self, text: str) -> dict:
        result = {}

        for letter in text.lower():
            if letter in self.all_letters:
                result[letter] = result.get(letter, 0) + 1

        return result
    
    def accunrancy_letter(self, count_letters: dict) -> dict:
        total_letter = sum(num_let for num_let in count_letters.values())
        accurancy = {}

        for num_letter in count_letters.items():
            accurancy[num_letter[0]] = num_letter[1]*100/total_letter

        return accurancy
    
    def detect_proba_language(self, accurancy: dict) -> tuple:
        result_by_language = {}
        for language in self.all_accu_country:
            temp=0
            for letter in self.all_accu_country[language].items():
                get_freq = accurancy.get(letter[0], 0)
                temp += (get_freq-letter[1]) ** 2
        
            result_by_language[language] = temp

        return result_by_language
    
    def find_the_dominant(self, language_poba: tuple) -> tuple:
        temp_final = None

        for result in language_poba.items():
            if temp_final is None:
                temp_final=result
            elif temp_final[1] > result[1]:
                temp_final=result

        return temp_final
    
    def task_detector(self, text: str) -> tuple:
        counter = self.counter_letter_in_text(text=text)
        accurancy = self.accunrancy_letter(count_letters=counter)
        proba = self.detect_proba_language(accurancy=accurancy)
        return proba