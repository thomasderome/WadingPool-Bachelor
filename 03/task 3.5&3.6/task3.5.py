import json

string = """
Hoy me desperté temprano porque el sol brillaba en el cielo.
Desayuné rápido: pan con mantequilla y un vaso de leche.
Salí de casa y caminé hacia el río cercano.
El canto de los pájaros llenaba el aire fresco de la mañana.
Vi flores de muchos colores a lo largo del camino.
Los prados estaban verdes y tranquilos bajo el sol.
Unas vacas pastaban lentamente en el campo.
Encontré un árbol viejo y me senté a descansar bajo su sombra.
La brisa movía suavemente las hojas y refrescaba mi rostro.
Un perro pasó corriendo y ladró amigablemente.
Saqué algunas fotos de la hermosa naturaleza.
Más tarde hice un pequeño picnic junto al río.
El agua brillaba con reflejos del sol de la tarde.
Niños jugaban y reían en la orilla del río.
Leí un libro mientras escuchaba el sonido del agua.
Al mediodía regresé a casa con una sensación de paz.
El aire puro me hizo sentir renovado y alegre.
Por la tarde cociné una comida sencilla y deliciosa.
Al anochecer, observé las estrellas desde mi ventana.
Fue un día tranquilo y maravilloso que recordaré siempre.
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
        proba = self.detect_proba_language(accurancy=accurancy)
        country = self.find_the_dominant(language_poba=proba)
        return country, proba

Lg_detect = Language_detector()
country, proba = Lg_detect.task_detector(text=string)
print(f"The potential country is: {country[0]} with a score: {country[1]}")
print(f"\n{proba}")
