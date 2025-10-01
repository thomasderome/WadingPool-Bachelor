import json

string = """
I live in a busy city full of lights and noise.
Every morning, I wake up to the sound of traffic outside my window.
The streets are always crowded with people hurrying to work.
I like to walk to the nearby park to enjoy some quiet.
Skyscrapers rise high above the streets, reflecting the sunlight.
The smell of coffee from nearby cafes is everywhere.
Sometimes I take the subway to explore different neighborhoods.
Each area has its own unique shops and restaurants.
Street musicians play music on corners, creating a lively atmosphere.
I enjoy watching the sunset from the top of a tall building.
At night, the city lights sparkle like stars on the ground.
Restaurants are full of people sharing meals and conversations.
I often meet friends at a small coffee shop in the city center.
We talk about our day and plan for the weekend.
Sometimes, it is hard to find quiet in the city.
But the city also offers endless opportunities and excitement.
I love discovering new streets and hidden places.
The energy of the city is inspiring and motivating.
Even after a long day, I feel alive and connected.
City life can be exhausting, but it is always full of surprises.
"""

class Language_detector:
    def __init__(self):
        self.all_letters = self.get_all_letters()
        self.all_accu_country = self.get_lett_accu_country()

    def get_all_letters(self) -> str:
        with open('all_letters.json') as f:
            all_letters = json.load(f)
            f.close()
        
        return all_letters
    
    def get_lett_accu_country(self) -> dict:
        with open('letter_frequency_traite.json', 'r') as f:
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
        print(accurancy)
        proba = self.detect_proba_language(accurancy=accurancy)
        country = self.find_the_dominant(language_poba=proba)
        return country, proba

Lg_detect = Language_detector()
country, proba = Lg_detect.task_detector(text=string)
print(f"The potential country is: {country[0]} with a score: {country[1]}")
print(f"\n{proba}")
